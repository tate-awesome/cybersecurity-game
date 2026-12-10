from .core.canvas import Canvas
from PySide6.QtWidgets import QWidget
from ...app_core import Context


class DefenderWorldMap(Canvas):
    '''
    Defender-page counterpart to WorldMap: draws the client boat's trail and
    heading from context.buffer.defender_map/defender_modbus (AP-polled
    telemetry) instead of context.buffer.submarine/modbus (sniffed
    MetaPackets) - a direct port of DefenderV0's old draw_defender_map
    closure as a reusable Canvas, so it can be selected as a modbus_model_panel
    model like WorldMap/House already are.
    '''

    def __init__(self, master: QWidget, context: Context):
        super().__init__(master, context, ((0, 0), (200, 200)))
        self.map_buffer = context.buffer.defender_map
        self.modbus = context.buffer.defender_modbus

        def frame_callback():
            color = context.style.color
            self.draw.background(color("widget"))
            self.draw.grid_lines(color("border"), color("accent"), color("text"), color("widget"))

            positions = self.map_buffer.get_path("client_clean")
            rows = []
            if positions:
                self.draw.line(positions, color("incoming"))
                bearing = self.modbus.get_single("theta", "client_clean")
                if bearing is not None:
                    self.draw.boat(positions[-1], bearing, color("incoming"), color("text"))
                rows.append((context.labels.get("map_legend_client"), color("incoming"),
                             self.draw.coordinates(positions[-1])))

            self.draw.map_crosshairs(self.hover_pos, rows, color("text"), color("widget"))

        def frame_key():
            # The path only grows by its latest point, so it stands in for it
            return self.map_buffer.get_latest("client_clean"), self.modbus.get_single("theta", "client_clean")

        self.set_frame_callback(frame_callback)
        self.frame_key = frame_key
        self.start_animation()
