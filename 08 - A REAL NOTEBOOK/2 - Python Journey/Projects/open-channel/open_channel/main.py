import gi
gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Gtk, Adw, GLib, Gio, GObject, cairo

import threading
import concurrent.futures
import math

from open_channel.core.validator import validate_inputs, ValidationError
from open_channel.core.hydraulics import HydraulicsEngine, ChannelInput, ChannelResult, SweepRow
from open_channel.core.exporter import Exporter


class InputPanel(Adw.PreferencesPage):
    def __init__(self, on_calculate_callback):
        super().__init__()
        self.on_calculate_callback = on_calculate_callback

        group = Adw.PreferencesGroup(title="Channel Parameters", description="Enter hydraulic properties for a prismatic rectangular channel.")
        self.add(group)

        self.discharge_row = Adw.EntryRow(title="Discharge Q (m³/s)")
        self.discharge_row.set_text("2.0")
        group.add(self.discharge_row)

        self.width_row = Adw.EntryRow(title="Channel Width b (m)")
        self.width_row.set_text("2.0")
        group.add(self.width_row)

        self.slope_row = Adw.EntryRow(title="Bed Slope S (m/m)")
        self.slope_row.set_text("0.001")
        group.add(self.slope_row)

        self.mannings_row = Adw.EntryRow(title="Manning Coefficient n")
        self.mannings_row.set_text("0.015")
        group.add(self.mannings_row)

        calc_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        calc_box.set_margin_top(18)
        calc_box.set_margin_bottom(18)
        calc_box.set_margin_start(18)
        calc_box.set_margin_end(18)

        self.calc_btn = Gtk.Button(label="Calculate Normal Depth")
        self.calc_btn.add_css_class("suggested-action")
        self.calc_btn.add_css_class("pill")
        self.calc_btn.connect("clicked", self._on_calculate_clicked)
        calc_box.append(self.calc_btn)

        self.spinner = Gtk.Spinner()
        self.spinner.set_halign(Gtk.Align.CENTER)
        calc_box.append(self.spinner)

        group.add(calc_box)

    def _on_calculate_clicked(self, button):
        self.on_calculate_callback()

    def get_values(self):
        return (
            self.discharge_row.get_text(),
            self.width_row.get_text(),
            self.slope_row.get_text(),
            self.mannings_row.get_text()
        )

    def set_loading(self, loading: bool):
        self.calc_btn.set_sensitive(not loading)
        if loading:
            self.spinner.start()
        else:
            self.spinner.stop()


class ResultsPanel(Adw.PreferencesPage):
    def __init__(self):
        super().__init__()
        group = Adw.PreferencesGroup(title="Hydraulic Results", description="Calculated flow parameters and regime classification.")
        self.add(group)

        self.yn_row = Adw.ActionRow(title="Normal Depth (yₙ)", subtitle="—")
        group.add(self.yn_row)

        self.v_row = Adw.ActionRow(title="Mean Velocity (V)", subtitle="—")
        group.add(self.v_row)

        self.fr_row = Adw.ActionRow(title="Froude Number (Fr)", subtitle="—")
        group.add(self.fr_row)

        self.regime_row = Adw.ActionRow(title="Flow Regime", subtitle="—")
        group.add(self.regime_row)

        self.r_row = Adw.ActionRow(title="Hydraulic Radius (R)", subtitle="—")
        group.add(self.r_row)

        self.p_row = Adw.ActionRow(title="Wetted Perimeter (P)", subtitle="—")
        group.add(self.p_row)

        self.d_row = Adw.ActionRow(title="Hydraulic Depth (D)", subtitle="—")
        group.add(self.d_row)

    def update_results(self, res: ChannelResult):
        self.yn_row.set_subtitle(f"{res.normal_depth:.4f} m")
        self.v_row.set_subtitle(f"{res.mean_velocity:.4f} m/s")
        self.fr_row.set_subtitle(f"{res.froude_number:.4f}")
        self.regime_row.set_subtitle(res.flow_regime)
        self.r_row.set_subtitle(f"{res.hydraulic_radius:.4f} m")
        self.p_row.set_subtitle(f"{res.wetted_perimeter:.4f} m")
        self.d_row.set_subtitle(f"{res.hydraulic_depth:.4f} m")


class ChartPanel(Gtk.Box):
    def __init__(self):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        self.set_vexpand(True)
        self.set_hexpand(True)

        self.sweep = []
        self.normal_depth = 0.0
        self.target_q = 0.0

        self.drawing_area = Gtk.DrawingArea()
        self.drawing_area.set_vexpand(True)
        self.drawing_area.set_hexpand(True)
        self.drawing_area.set_draw_func(self._draw_chart)
        self.append(self.drawing_area)

    def plot_curve(self, sweep: list[SweepRow], normal_depth: float, target_q: float):
        self.sweep = sweep
        self.normal_depth = normal_depth
        self.target_q = target_q
        self.drawing_area.queue_draw()

    def _draw_chart(self, area, cr, width, height):
        # Background
        cr.set_source_rgb(0.98, 0.98, 0.98)
        cr.paint()

        margin = 60
        plot_w = width - 2 * margin
        plot_h = height - 2 * margin

        if plot_w <= 0 or plot_h <= 0:
            return

        # Title & Labels
        cr.set_source_rgb(0.2, 0.2, 0.2)
        cr.select_font_face("Sans", cairo.FontSlant.NORMAL, cairo.FontWeight.BOLD)
        cr.set_font_size(14)
        cr.move_to(margin, 35)
        cr.show_text("Rating Curve (Discharge vs. Depth)")

        cr.set_font_size(11)
        cr.move_to(width / 2 - 50, height - 15)
        cr.show_text("Discharge Q (m³/s)")

        # Rotate for Y axis label
        cr.save()
        cr.translate(20, height / 2 + 50)
        cr.rotate(-math.pi / 2)
        cr.move_to(0, 0)
        cr.show_text("Water Depth y (m)")
        cr.restore()

        if not self.sweep:
            cr.set_source_rgb(0.5, 0.5, 0.5)
            cr.move_to(width / 2 - 60, height / 2)
            cr.show_text("No calculation data available.")
            return

        max_q = max(r.discharge for r in self.sweep) * 1.1
        max_y = max(r.depth for r in self.sweep) * 1.1
        if max_q == 0: max_q = 1.0
        if max_y == 0: max_y = 1.0

        # Draw axes box
        cr.set_source_rgb(0.8, 0.8, 0.8)
        cr.set_line_width(1.0)
        cr.rectangle(margin, margin, plot_w, plot_h)
        cr.stroke()

        # Grid lines
        for i in range(5):
            gx = margin + (plot_w / 4) * i
            gy = margin + (plot_h / 4) * i
            cr.set_source_rgb(0.9, 0.9, 0.9)
            cr.move_to(gx, margin)
            cr.line_to(gx, margin + plot_h)
            cr.move_to(margin, gy)
            cr.line_to(margin + plot_w, gy)
            cr.stroke()

        # Plot curve Q vs y
        cr.set_source_rgb(0.11, 0.44, 0.85)  # Adw blue
        cr.set_line_width(2.5)

        first = True
        for r in self.sweep:
            px = margin + (r.discharge / max_q) * plot_w
            py = margin + plot_h - (r.depth / max_y) * plot_h
            if first:
                cr.move_to(px, py)
                first = False
            else:
                cr.line_to(px, py)
        cr.stroke()

        # Mark normal depth horizontal line
        ny_py = margin + plot_h - (self.normal_depth / max_y) * plot_h
        cr.set_source_rgb(0.88, 0.11, 0.14)  # Red alert
        cr.set_dash([4.0, 4.0])
        cr.move_to(margin, ny_py)
        cr.line_to(margin + plot_w, ny_py)
        cr.stroke()
        cr.set_dash([])  # reset dash

        # Mark target discharge vertical line
        t_px = margin + (self.target_q / max_q) * plot_w
        cr.set_source_rgb(0.15, 0.63, 0.41)  # Green success
        cr.set_dash([2.0, 2.0])
        cr.move_to(t_px, margin)
        cr.line_to(t_px, margin + plot_h)
        cr.stroke()
        cr.set_dash([])

        # Legend
        lx = margin + 15
        ly = margin + 20
        cr.set_source_rgb(1.0, 1.0, 1.0)
        cr.rectangle(lx, ly, 180, 55)
        cr.fill_preserve()
        cr.set_source_rgb(0.8, 0.8, 0.8)
        cr.set_line_width(0.8)
        cr.stroke()

        cr.set_source_rgb(0.2, 0.2, 0.2)
        cr.set_font_size(10)
        cr.move_to(lx + 10, ly + 18)
        cr.show_text(f"— Rating Curve Q(y)")
        cr.move_to(lx + 10, ly + 35)
        cr.show_text(f"- - Normal Depth yₙ = {self.normal_depth:.3f}m")
        cr.move_to(lx + 10, ly + 52)
        cr.show_text("· · Target Q")


class TablePanel(Gtk.Box):
    def __init__(self, parent_window):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        self.parent_window = parent_window
        self.set_margin_top(12)
        self.set_margin_bottom(12)
        self.set_margin_start(12)
        self.set_margin_end(12)
        self.sweep_data = []

        header_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        self.append(header_box)

        title = Gtk.Label(label="Depth Sweep Results", xalign=0)
        title.add_css_class("title-3")
        header_box.append(title)

        header_box.append(Gtk.Box(hexpand=True))

        self.export_btn = Gtk.Button(label="Export CSV...")
        self.export_btn.add_css_class("pill")
        self.export_btn.set_sensitive(False)
        self.export_btn.connect("clicked", self._on_export_clicked)
        header_box.append(self.export_btn)

        # Scrolled window & ColumnView
        scrolled = Gtk.ScrolledWindow()
        scrolled.set_vexpand(True)
        scrolled.set_hexpand(True)
        self.append(scrolled)

        self.list_store = Gio.ListStore.new(SweepItem)
        self.selection = Gtk.SingleSelection.new(self.list_store)
        self.column_view = Gtk.ColumnView.new(self.selection)
        self.column_view.set_vexpand(True)
        scrolled.set_child(self.column_view)

        # Columns
        self._add_column("Depth (m)", lambda item: f"{item.depth:.3f}")
        self._add_column("Discharge (m³/s)", lambda item: f"{item.discharge:.3f}")
        self._add_column("Velocity (m/s)", lambda item: f"{item.velocity:.3f}")
        self._add_column("Froude Number", lambda item: f"{item.froude:.3f}")

    def _add_column(self, title, attr_getter):
        factory = Gtk.SignalListItemFactory()
        factory.connect("setup", lambda factory, item: item.set_child(Gtk.Label(xalign=0)))
        factory.connect("bind", lambda factory, item: item.get_child().set_label(attr_getter(item.get_item())))
        column = Gtk.ColumnViewColumn.new(title, factory)
        column.set_expand(True)
        self.column_view.append_column(column)

    def update_sweep(self, sweep: list[SweepRow]):
        self.sweep_data = sweep
        self.list_store.remove_all()
        for row in sweep:
            self.list_store.append(SweepItem(row))
        self.export_btn.set_sensitive(len(sweep) > 0)

    def _on_export_clicked(self, btn):
        dialog = Gtk.FileDialog()
        dialog.set_title("Export CSV Sweep")
        dialog.set_initial_name("open_channel_sweep.csv")
        dialog.save(self.parent_window, None, self._on_save_finish)

    def _on_save_finish(self, dialog, result):
        try:
            file = dialog.save_finish(result)
            if file:
                path = file.get_path()
                Exporter.export_csv(path, self.sweep_data)
                
                toast = Adw.Toast.new("CSV exported successfully.")
                self.parent_window.toast_overlay.add_toast(toast)
        except Exception as e:
            dialog_err = Adw.AlertDialog.new("Export Failed", str(e))
            dialog_err.add_response("ok", "OK")
            dialog_err.present(self.parent_window)


class SweepItem(GObject.GObject):
    def __init__(self, row: SweepRow):
        super().__init__()
        self.depth = row.depth
        self.discharge = row.discharge
        self.velocity = row.velocity
        self.froude = row.froude


class MainWindow(Adw.ApplicationWindow):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.set_title("Manning Lab — Open-Channel Hydraulics")
        self.set_default_size(1050, 700)

        # ToolbarView & HeaderBar
        toolbar_view = Adw.ToolbarView()
        self.set_content(toolbar_view)

        header = Adw.HeaderBar()
        toolbar_view.add_top_bar(header)

        self.toast_overlay = Adw.ToastOverlay()
        toolbar_view.set_content(self.toast_overlay)

        split_view = Adw.NavigationSplitView()
        self.toast_overlay.set_child(split_view)

        # Sidebar (Inputs)
        sidebar_page = Adw.NavigationPage.new(self._create_sidebar(), "Parameters")
        split_view.set_sidebar(sidebar_page)

        # Content area (Results + Chart + Table tabs)
        content_page = Adw.NavigationPage.new(self._create_content_area(), "Analysis")
        split_view.set_content(content_page)

        # Run initial calculation with sample defaults
        GLib.idle_add(self.calculate)

    def _create_sidebar(self):
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        self.input_panel = InputPanel(on_calculate_callback=self.calculate)
        
        scrolled = Gtk.ScrolledWindow()
        scrolled.set_vexpand(True)
        scrolled.set_child(self.input_panel)
        box.append(scrolled)
        return box

    def _create_content_area(self):
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        
        view_stack = Adw.ViewStack()
        
        self.results_panel = ResultsPanel()
        view_stack.add_titled_with_icon(self.results_panel, "results", "Summary", "view-list-symbolic")

        self.chart_panel = ChartPanel()
        view_stack.add_titled_with_icon(self.chart_panel, "chart", "Rating Curve", "x-office-presentation-symbolic")

        self.table_panel = TablePanel(self)
        view_stack.add_titled_with_icon(self.table_panel, "table", "Depth Sweep", "view-grid-symbolic")

        switcher_bar = Adw.ViewSwitcherBar()
        switcher_bar.set_stack(view_stack)

        header_bar_switcher = Adw.ViewSwitcher()
        header_bar_switcher.set_stack(view_stack)
        
        box.append(view_stack)
        box.append(switcher_bar)
        
        switcher_bar.set_reveal(True)

        return box

    def calculate(self):
        try:
            q_str, b_str, s_str, n_str = self.input_panel.get_values()
            inp = validate_inputs(q_str, b_str, s_str, n_str)
        except ValidationError as e:
            dialog = Adw.AlertDialog.new("Invalid Input", str(e))
            dialog.add_response("ok", "OK")
            dialog.present(self)
            return

        self.input_panel.set_loading(True)

        # Run calculation in background thread to never block GTK main loop
        executor = concurrent.futures.ThreadPoolExecutor(max_workers=1)
        future = executor.submit(self._run_engine, inp)
        future.add_done_callback(lambda f: GLib.idle_add(self._on_calculation_finished, f))

    def _run_engine(self, inp: ChannelInput):
        try:
            result = HydraulicsEngine.evaluate(inp)
            max_d = max(result.normal_depth * 2.0, 5.0)
            sweep = HydraulicsEngine.generate_sweep(inp, max_depth=max_d, steps=50)
            return inp, result, sweep, None
        except Exception as e:
            return inp, None, None, str(e)

    def _on_calculation_finished(self, future):
        self.input_panel.set_loading(False)
        try:
            inp, result, sweep, err = future.result()
            if err:
                dialog = Adw.AlertDialog.new("Calculation Error", err)
                dialog.add_response("ok", "OK")
                dialog.present(self)
                return

            self.results_panel.update_results(result)
            self.chart_panel.plot_curve(sweep, result.normal_depth, inp.discharge)
            self.table_panel.update_sweep(sweep)

            toast = Adw.Toast.new("Normal depth calculated successfully.")
            self.toast_overlay.add_toast(toast)
        except Exception as e:
            dialog = Adw.AlertDialog.new("Error", str(e))
            dialog.add_response("ok", "OK")
            dialog.present(self)


class OpenChannelApp(Adw.Application):
    def __init__(self):
        super().__init__(application_id="org.gnome.ManningLab", flags=Gio.ApplicationFlags.FLAGS_NONE)

    def do_activate(self):
        win = self.props.active_window
        if not win:
            win = MainWindow(application=self)
        win.present()


def main():
    app = OpenChannelApp()
    app.run(None)


if __name__ == "__main__":
    main()
