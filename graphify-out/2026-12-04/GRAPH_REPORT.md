# Graph Report - cybersecurity-game  (2026-12-04)

## Corpus Check
- 341 files · ~284,999 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 32 file(s) not represented in the graph (top: .ino 8, .pcap 5, .pcapng 4)

## Summary
- 5072 nodes · 10698 edges · 261 communities (87 shown, 174 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 518 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5003b4e1`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Canvas
- .fill_base
- MetaPacket
- PreferencesData
- ProcessManager
- .theme_family
- confirm_dialog
- describe.py
- geometry.py
- TransactionManager
- Replay
- Footer
- FilterModal
- Panes
- Prod/Host_API.py
- ToastCard
- PacketTreeview
- NetworkMesh
- PacketBuffer
- VisualBackground
- WorkspaceButton
- SessionRecorder
- WorkspaceSorter
- Toast
- SettingsSection
- DefenderStatusBuffer
- .__init__
- PacketColumnsModal
- AttackHMI_relay_ramp_attack.py
- FindBar
- record_schema.py
- .brush
- ._build_stylesheet
- Draw
- .apply_theme
- ConfigEditor
- docking.py
- LocalizationManager
- .save_theme
- Context
- WifiForm
- Style
- WifiBaseClass
- HVACChart
- QWidget
- SettingsPage
- LayoutEditor
- CombinedTable
- _DressedWidgets
- Preferences
- packet_filter.py
- frame_callback
- HostModal
- Performance
- ViewPort
- Wifi
- TabStrip
- Modify
- KeyBinds
- .build_appearance_tab
- ModbusBuffer
- FadeIn
- .field_options
- Rows
- .leaf
- Meter
- SlidersForm
- InputManager
- Attack
- CycleBox
- themes.py
- Camera
- DefenderModbusBuffer
- Constellation
- App
- PageManager
- FlowLayout
- launch.py
- DragHandle
- wifi_windows.py
- VariableModal
- PrivilegedHelper
- .color
- Router
- server.py
- Draw
- core/transforms.py
- ChoiceList
- PauseMenu
- .__init__
- WaveGrid
- Toasts
- Camera
- message
- VectorField
- palette_generator.py
- DragPayload
- compile_filter
- DockArea
- MapBuffer
- menu_bar.py
- NoteBrowser
- SummaryDrawer
- Json
- ._draw_text
- ComboColumn
- .fixed_width_wrapper
- _Grip
- .record
- ListZone
- ArpSpoofer
- FlagsForm
- SmoothWheel
- StripChartBase
- APPoller
- StatusBell
- QWidget
- _Dim
- .columnconfigure
- PopupEntrance
- host.py
- Notice
- WindowEdges
- .connect_to_saved_wifi
- QWidget
- Report
- Builder
- SettingsSection
- RecordFilter
- AnimationManager
- TitleMenu
- WorkspaceSelectPage
- ToggleLightDarkMode
- MitmTable
- NetFilterQueue
- PopupWindow
- MaterialEditor
- .add_deadspace
- .integer
- KalmanToggleForm
- Denier
- sys
- widgets/__init__.py
- MetaStatus
- ShiftWheel
- Wifi
- .strip_chart_layout
- SelectBackground
- paint_panel
- MainWindow
- CornerControls
- Master
- Slave
- NativeFrame
- VisualPalette
- MaterialEditorPopup
- Kalman
- IP Forwarding
- WindowDrag
- Map
- Builder
- Dev/Host_API.py
- link.py
- Install NMap
- _PollUnpacker
- FileStream
- NMap Scan Failed
- Wi-Fi Control Unavailable
- WindowControls
- .save_current_page
- .prepare_page_config
- blurred_shape
- ButtonModal
- DropZone
- MenuBar
- ToggleButton
- GrowingButton
- frame_callback
- .authored_weights
- Can't Reach the Access Point
- Cyber-ICS Training Platform
- Host Not Found
- ARP Spoof Error
- _RightZoneRoom
- PooledCanvasMixin
- Capture File Error
- DoS Attack Didn't Start
- ._scan_for_networks
- NFQ Error
- Builder
- No Network Connection
- QRect
- Table
- BuildInfo
- No Wi-Fi Adapter
- Sniffer Didn't Start
- frame_callback
- context_manager.py
- Wi-Fi Connection Failed
- Overlay
- Network Not Found
- No Saved Connection
- .build_menu_bar_section
- Wi-Fi Is Off
- WinDivert Couldn't Open
- QWidget
- ContextManager
- .__init__
- important_buttons/__init__.py
- SelectRegisterPreset
- ModalWindow
- Scrim
- NMapper
- FindField
- EditBackgroundChoices
- StreamIncomingPacketsToMcap
- ToggleDebugLabels
- Proximity
- _DrawerLayout
- PausePacketConsole
- ToggleFullscreen
- ToggleNetworkGraphRingView
- table.py
- ToggleStripChartAutoFit
- flusher.py
- random

## God Nodes (most connected - your core abstractions)
1. `ContextManager` - 147 edges
2. `Style` - 114 edges
3. `ImportantButton` - 114 edges
4. `Overlay` - 85 edges
5. `MenuBar` - 64 edges
6. `MetaPacket` - 63 edges
7. `ConfigEditor` - 62 edges
8. `BaseForm` - 62 edges
9. `DockArea` - 54 edges
10. `VisualPalette` - 53 edges

## Surprising Connections (you probably didn't know these)
- `Prebuilt Windows exe` --references--> `main()`  [INFERRED]
  README.md → game/dist.py
- `receive_data()` --indirect_call--> `encryption_key()`  [INFERRED]
  firmware/REST_API/Dev/Host_API.py → game/src/network/hardware/ap_commands.py
- `api_data()` --indirect_call--> `encryption_key()`  [INFERRED]
  firmware/REST_API/Dev/Host_API.py → game/src/network/hardware/ap_commands.py
- `status()` --indirect_call--> `encryption_key()`  [INFERRED]
  firmware/REST_API/Dev/Host_API.py → game/src/network/hardware/ap_commands.py
- `receive_data()` --indirect_call--> `encryption_key()`  [INFERRED]
  firmware/REST_API/Prod/Host_API.py → game/src/network/hardware/ap_commands.py

## Import Cycles
- 3-file cycle: `game/src/widgets/__init__.py -> game/src/widgets/panels/modbus_model/_builder.py -> game/src/widgets/panels/panel.py -> game/src/widgets/__init__.py`
- 3-file cycle: `game/src/widgets/__init__.py -> game/src/widgets/panels/network_activity/_builder.py -> game/src/widgets/panels/panel.py -> game/src/widgets/__init__.py`
- 3-file cycle: `game/src/widgets/__init__.py -> game/src/widgets/panels/network_hosts/_builder.py -> game/src/widgets/panels/panel.py -> game/src/widgets/__init__.py`
- 3-file cycle: `game/src/widgets/__init__.py -> game/src/widgets/panels/packet_console/_builder.py -> game/src/widgets/panels/panel.py -> game/src/widgets/__init__.py`
- 3-file cycle: `game/src/network/buffer/__init__.py -> game/src/network/buffer/buffer_manager.py -> game/src/network/buffer/meta_packet.py -> game/src/network/buffer/__init__.py`
- 4-file cycle: `game/src/network/buffer/__init__.py -> game/src/network/buffer/buffer_manager.py -> game/src/network/buffer/channels/__init__.py -> game/src/network/buffer/meta_packet.py -> game/src/network/buffer/__init__.py`
- 4-file cycle: `game/src/network/buffer/__init__.py -> game/src/network/buffer/buffer_manager.py -> game/src/network/buffer/channels/transaction_manager.py -> game/src/network/buffer/meta_packet.py -> game/src/network/buffer/__init__.py`
- 5-file cycle: `game/src/__init__.py -> game/src/app_core/app.py -> game/src/widgets/__init__.py -> game/src/widgets/frame_widgets/menu_bar.py -> game/src/widgets/frame_widgets/toasts.py -> game/src/__init__.py`
- 5-file cycle: `game/src/__init__.py -> game/src/app_core/app.py -> game/src/app_core/router.py -> game/src/pages/generic/__init__.py -> game/src/pages/generic/workspace.py -> game/src/__init__.py`
- 5-file cycle: `game/src/network/buffer/__init__.py -> game/src/network/buffer/buffer_manager.py -> game/src/network/buffer/channels/__init__.py -> game/src/network/buffer/channels/hvac_model.py -> game/src/network/buffer/meta_packet.py -> game/src/network/buffer/__init__.py`
- 5-file cycle: `game/src/network/buffer/__init__.py -> game/src/network/buffer/buffer_manager.py -> game/src/network/buffer/channels/__init__.py -> game/src/network/buffer/channels/modbus.py -> game/src/network/buffer/meta_packet.py -> game/src/network/buffer/__init__.py`
- 5-file cycle: `game/src/network/buffer/__init__.py -> game/src/network/buffer/buffer_manager.py -> game/src/network/buffer/channels/__init__.py -> game/src/network/buffer/channels/network_graph.py -> game/src/network/buffer/meta_packet.py -> game/src/network/buffer/__init__.py`
- 5-file cycle: `game/src/network/buffer/__init__.py -> game/src/network/buffer/buffer_manager.py -> game/src/network/buffer/channels/__init__.py -> game/src/network/buffer/channels/packet.py -> game/src/network/buffer/meta_packet.py -> game/src/network/buffer/__init__.py`
- 5-file cycle: `game/src/network/buffer/__init__.py -> game/src/network/buffer/buffer_manager.py -> game/src/network/buffer/channels/__init__.py -> game/src/network/buffer/channels/submarine_model.py -> game/src/network/buffer/meta_packet.py -> game/src/network/buffer/__init__.py`
- 5-file cycle: `game/src/network/buffer/__init__.py -> game/src/network/buffer/buffer_manager.py -> game/src/network/saved/__init__.py -> game/src/network/saved/file_stream.py -> game/src/network/buffer/meta_packet.py -> game/src/network/buffer/__init__.py`

## Communities (261 total, 174 thin omitted)

### Community 1 - "Canvas"
Cohesion: 0.14
Nodes (3): Canvas, DefenderWorldMap, WorldMap

### Community 2 - ".fill_base"
Cohesion: 0.12
Nodes (6): paint_abyss(), paint_noise_gradient(), paint_plasma(), _paint_through(), pyramid_blur(), value_noise()

### Community 3 - "MetaPacket"
Cohesion: 0.10
Nodes (3): Channel, Transaction, MetaPacket

### Community 7 - "confirm_dialog"
Cohesion: 0.05
Nodes (11): ClearSavedWorkspaceInputs, DeleteAllUserData, DeleteAllWorkspaceSavedData, SavePacketColumnsAsDefault, ask_to_quit(), QuitApplication, RefreshCurrentPage, ResetSavedWorkspaceLayout (+3 more)

### Community 8 - "describe.py"
Cohesion: 0.09
Nodes (28): dhcp_type(), dns_answers(), dns_question(), endpoints(), frame_kind(), handshake_message(), info(), is_dot11_control() (+20 more)

### Community 9 - "geometry.py"
Cohesion: 0.11
Nodes (8): canvas_fit(), padded_fit(), affine(), get_arc_points(), get_bearing(), rotate(), scale(), translate()

### Community 12 - "Footer"
Cohesion: 0.07
Nodes (7): _FollowResize, Footer, on_off(), on_off(), _Quiet, set_text(), tooltip()

### Community 14 - "Panes"
Cohesion: 0.10
Nodes (3): _SashCorners, _SashLight, Panes

### Community 15 - "Prod/Host_API.py"
Cohesion: 0.19
Nodes (9): status(), api_data(), dashboard(), _parse_packet(), receive_data(), send_command(), set_encryption(), status() (+1 more)

### Community 16 - "ToastCard"
Cohesion: 0.13
Nodes (3): NoticeContent, _Swallowed, ToastCard

### Community 20 - "PacketBuffer"
Cohesion: 0.07
Nodes (4): DefenderMapBuffer, _default_gateway_ip(), NetworkGraph, PacketBuffer

### Community 24 - "WorkspaceSorter"
Cohesion: 0.09
Nodes (4): WorkspaceSorter, delete(), create(), rename()

### Community 26 - "SettingsSection"
Cohesion: 0.10
Nodes (5): checked_value(), is_checked(), SettingsSection, save(), on_change()

### Community 29 - "PacketColumnsModal"
Cohesion: 0.10
Nodes (8): column_category(), column_position(), is_column_available(), PacketColumnsModal, autosave(), shown_columns(), tray_columns(), save()

### Community 33 - "record_schema.py"
Cohesion: 0.21
Nodes (5): link_of(), decode(), packet(), packet_from_meta(), raw_bytes()

### Community 35 - "._build_stylesheet"
Cohesion: 0.07
Nodes (3): at_opacity(), shaded(), face()

### Community 38 - "ConfigEditor"
Cohesion: 0.07
Nodes (5): ConfigEditor, walk(), in_layout(), remove_nested(), set_nested()

### Community 39 - "docking.py"
Cohesion: 0.14
Nodes (17): add_tab(), find(), from_tree(), split(), is_split(), leaf(), leaf_of(), move_panel() (+9 more)

### Community 42 - "Context"
Cohesion: 0.08
Nodes (12): delete_workspace(), DeleteWorkspaceDialog, drop_unused_labels(), make_workspace(), NewWorkspaceDialog, relist_workspace(), rename_workspace(), RenameWorkspaceDialog (+4 more)

### Community 43 - "WifiForm"
Cohesion: 0.11
Nodes (4): set_enabled(), set_read_only(), set_text(), WifiForm

### Community 46 - "HVACChart"
Cohesion: 0.10
Nodes (4): DefenderHVACChart, follow_theme(), HVACChart, SniffedHVACChart

### Community 47 - "QWidget"
Cohesion: 0.07
Nodes (6): _LentPlaceholder, PeekArrow, _SideStrip, _SideTitle, TabbedPane, bare_icon()

### Community 53 - "packet_filter.py"
Cohesion: 0.13
Nodes (12): conjugate(), empty_state(), Field, FilterError, join_pair(), normal_value(), parse(), Parser (+4 more)

### Community 54 - "frame_callback"
Cohesion: 0.15
Nodes (9): _edge_distance(), display_name(), draw_arrow(), draw_chip(), draw_label(), frame_callback(), label_size(), place() (+1 more)

### Community 55 - "HostModal"
Cohesion: 0.15
Nodes (5): HostModal, autosave(), autosave(), reset_all(), shown()

### Community 57 - "ViewPort"
Cohesion: 0.13
Nodes (3): padded_fit_uniform(), zoom_and_pan(), ViewPort

### Community 58 - "Wifi"
Cohesion: 0.11
Nodes (6): _list_item(), Wifi, finish(), on_notification(), on_notification(), WLAN_CONNECTION_PARAMETERS

### Community 64 - "FadeIn"
Cohesion: 0.12
Nodes (6): DesktopFade, FadeIn, covered(), settle(), uncovered(), FadeOut

### Community 67 - ".leaf"
Cohesion: 0.14
Nodes (3): read_note(), refresh_preview(), add()

### Community 69 - "SlidersForm"
Cohesion: 0.12
Nodes (5): push_submarine_settings(), submarine_settings_synced(), ShiftWheelSlider, SlidersForm, slider_callback()

### Community 71 - "Attack"
Cohesion: 0.18
Nodes (3): Attack, PreAttack, toggle_IP_Forward

### Community 73 - "themes.py"
Cohesion: 0.15
Nodes (9): button_radius(), is_hex(), _old_palette(), read_gradient(), read_theme(), resolve_materials(), shade(), style_setting() (+1 more)

### Community 79 - "FlowLayout"
Cohesion: 0.05
Nodes (4): FlowLayout, WrapLayout, _Gaps, Builder

### Community 81 - "launch.py"
Cohesion: 0.18
Nodes (7): HelperHandle, _PopenHandle, spawn(), _spawn_linux(), _spawn_mac(), _spawn_windows(), _WindowsHandle

### Community 83 - "wifi_windows.py"
Cohesion: 0.12
Nodes (16): DOT11_SSID, GUID, _guid_bytes(), WLAN_ASSOCIATION_ATTRIBUTES, WLAN_AVAILABLE_NETWORK, WLAN_AVAILABLE_NETWORK_LIST, WLAN_CONNECTION_ATTRIBUTES, WLAN_CONNECTION_NOTIFICATION_DATA (+8 more)

### Community 84 - "VariableModal"
Cohesion: 0.20
Nodes (3): VariableModal, autosave(), reset_all()

### Community 88 - "server.py"
Cohesion: 0.10
Nodes (10): Sniffer, build_capability(), _Echo, _ContextStub, _dispatch(), run(), flusher(), run_from_argv() (+2 more)

### Community 90 - "core/transforms.py"
Cohesion: 0.22
Nodes (5): padded_fit_uniform(), padded_fit_uniform_reverse(), shorten_line(), zoom_and_pan(), zoom_and_pan_reverse()

### Community 99 - "palette_generator.py"
Cohesion: 0.24
Nodes (9): _at_lightness(), borders(), contrast(), generate(), _hex(), _hls(), inset(), lightness() (+1 more)

### Community 100 - "DragPayload"
Cohesion: 0.11
Nodes (4): CategoryChip, checkbox(), WorkspaceChip, DragPayload

### Community 101 - "compile_filter"
Cohesion: 0.14
Nodes (9): compile_filter(), build(), between(), side(), end(), end_matches(), nickname(), is_broadcast() (+1 more)

### Community 102 - "DockArea"
Cohesion: 0.07
Nodes (3): DockArea, visit(), drain_evenly()

### Community 105 - "menu_bar.py"
Cohesion: 0.04
Nodes (18): ButtonGroup, offered_sections(), GoBackToPreviousPage, GoForwardToNextPage, OpenPauseMenu, SaveLayoutShapeAsDefault, SaveLayoutWeightsAsDefault, ToggleBookmark (+10 more)

### Community 107 - "SummaryDrawer"
Cohesion: 0.10
Nodes (3): fade_in(), SummaryDrawer, update()

### Community 108 - "Json"
Cohesion: 0.08
Nodes (4): Json, _dialog_parent(), file_dialog(), Paths

### Community 112 - "_Grip"
Cohesion: 0.15
Nodes (3): _Grip, _SashGrip, _ShadowWatch

### Community 113 - ".record"
Cohesion: 0.13
Nodes (5): action(), mark(), poll(), status(), clicked()

### Community 116 - "FlagsForm"
Cohesion: 0.24
Nodes (3): FlagsForm, HVACFlagsForm, SubmarineFlagsForm

### Community 121 - "APPoller"
Cohesion: 0.09
Nodes (12): ap_tunnel_enabled(), ap_tunnel_key(), encryption_enabled(), _hvac_send(), push_hvac_settings(), read_hvac_state(), set_ap_tunnel(), set_encryption() (+4 more)

### Community 122 - "StatusBell"
Cohesion: 0.11
Nodes (10): page_tokens(), StatusBell, build_nav(), go(), on_filter(), refresh(), render(), shown() (+2 more)

### Community 123 - "QWidget"
Cohesion: 0.13
Nodes (4): HideEffect, Layer, PageTransition, TransitionOverlay

### Community 124 - "_Dim"
Cohesion: 0.11
Nodes (4): _Dim, _Drawer, _FollowResize, _OnHide

### Community 128 - "Notice"
Cohesion: 0.12
Nodes (3): Notice, _BufferShim, read()

### Community 131 - ".connect_to_saved_wifi"
Cohesion: 0.23
Nodes (4): finish(), on_activated(), on_state_changed(), on_timeout()

### Community 132 - "QWidget"
Cohesion: 0.12
Nodes (3): is_switch(), SettingCell, TopLayout

### Community 136 - "RecordFilter"
Cohesion: 0.14
Nodes (3): header(), RecordFilter, RetentionPolicy

### Community 137 - "AnimationManager"
Cohesion: 0.07
Nodes (4): AnimationManager, CallbackRegistry, ClickManager, _GlobalClickFilter

### Community 142 - "NetFilterQueue"
Cohesion: 0.10
Nodes (3): NetFilterQueueBaseClass, NetFilterQueue, NetFilterQueue

### Community 147 - "KalmanToggleForm"
Cohesion: 0.18
Nodes (7): hvac_kalman_enabled(), kalman_enabled(), set_hvac_kalman(), set_kalman(), set_submarine_kalman(), submarine_kalman_enabled(), KalmanToggleForm

### Community 149 - "sys"
Cohesion: 0.23
Nodes (3): build_name(), main(), write_build_info()

### Community 150 - "widgets/__init__.py"
Cohesion: 0.07
Nodes (15): NetworkDiagramCanvas, StripChart, form_order(), Scrollable, TextArea, panel(), HVACKalmanToggleForm, SubmarineKalmanToggleForm (+7 more)

### Community 151 - "MetaStatus"
Cohesion: 0.10
Nodes (6): StatusBuffer, MetaStatus, kind_color(), sheet(), open_notice(), session_stamp()

### Community 155 - "Wifi"
Cohesion: 0.11
Nodes (3): _in_nm_context(), Wifi, cached()

### Community 156 - ".strip_chart_layout"
Cohesion: 0.18
Nodes (6): choose_time_step(), decimals_for_step(), format_max_decimals(), format_tick(), nice_number(), nice_ticks()

### Community 159 - "paint_panel"
Cohesion: 0.09
Nodes (5): bar_inset(), minimized_thickness(), paint_mark(), _Peek, paint_panel()

### Community 165 - "VisualPalette"
Cohesion: 0.10
Nodes (5): draw_vessel(), draw_glow(), Visual, VisualPalette, Telemetry

### Community 169 - "IP Forwarding"
Cohesion: 0.40
Nodes (4): IP Forwarding, Linux, macOS / other systems, Windows

### Community 174 - "Dev/Host_API.py"
Cohesion: 0.23
Nodes (7): api_data(), dashboard(), _parse_packet(), receive_data(), send_command(), set_encryption(), set_target()

### Community 176 - "Install NMap"
Cohesion: 0.50
Nodes (3): Fix, Install NMap, Still not found?

### Community 179 - "NMap Scan Failed"
Cohesion: 0.50
Nodes (3): Common causes, NMap Scan Failed, Then

### Community 180 - "Wi-Fi Control Unavailable"
Cohesion: 0.50
Nodes (3): Linux, Wi-Fi Control Unavailable, Windows

### Community 187 - "ButtonModal"
Cohesion: 0.13
Nodes (5): EditModelStyle, EditStripChartStyle, RefreshAndCloseOverlay, SettingsOverlayButton, ButtonModal

### Community 188 - "DropZone"
Cohesion: 0.09
Nodes (3): DropZone, _Indicator, RowZone

### Community 189 - "MenuBar"
Cohesion: 0.06
Nodes (12): quote(), BoatMotion, Sprites, Triangle, TitlePage, WorkspacePage, NotFound, Page (+4 more)

### Community 192 - "frame_callback"
Cohesion: 0.67
Nodes (3): frame_callback(), sprite(), sprite_enabled()

### Community 193 - ".authored_weights"
Cohesion: 0.33
Nodes (3): valid(), walk(), walk()

### Community 196 - "Cyber-ICS Training Platform"
Cohesion: 0.22
Nodes (6): graphify, Cyber-ICS Training Platform, Intended use, Prebuilt Windows exe, Repository layout, The game lives in [`game/`](game/)

### Community 204 - "._scan_for_networks"
Cohesion: 0.36
Nodes (4): finish(), on_last_scan_changed(), on_scanned(), on_timeout()

### Community 208 - "QRect"
Cohesion: 0.08
Nodes (3): _Chip, _DropPreview, DropTarget

### Community 209 - "Table"
Cohesion: 0.29
Nodes (4): Table, fill_order(), key(), spread_order()

### Community 213 - "frame_callback"
Cohesion: 0.67
Nodes (3): frame_callback(), sprite(), sprite_enabled()

### Community 214 - "context_manager.py"
Cohesion: 0.05
Nodes (4): Buffer, _is_global(), _resolve_local_mac(), Process

### Community 226 - "ContextManager"
Cohesion: 0.07
Nodes (14): ContextManager, apply_scale_about(), House, MarkdownModal, BaseForm, ModeForm, APTunnelForm, ArpForm (+6 more)

### Community 229 - "important_buttons/__init__.py"
Cohesion: 0.02
Nodes (38): AbortAllNetworkActions, ImportantButton, open_in_browser(), PanelButton, CheckboxOverlay, ChooseShownDefenderFlagForms, ChooseShownDefenderModbusForms, ChooseShownModbusTableForms (+30 more)

### Community 235 - "NMapper"
Cohesion: 0.14
Nodes (3): NMapper, InterfaceManager, job()

### Community 248 - "table.py"
Cohesion: 0.33
Nodes (3): align_decimals(), format_number(), fraction_width()

### Community 251 - "flusher.py"
Cohesion: 0.83
Nodes (3): flush(), flush_all(), run()

## Knowledge Gaps
- **174 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ContextManager` connect `ContextManager` to `ProcessManager`, `confirm_dialog`, `AnimationManager`, `widgets/__init__.py`, `ShiftWheel`, `.apply_theme`, `VisualPalette`, `docking.py`, `LocalizationManager`, `Style`, `Preferences`, `Performance`, `MenuBar`, `KeyBinds`, `InputManager`, `PageManager`, `PrivilegedHelper`, `context_manager.py`, `Router`, `Toasts`, `important_buttons/__init__.py`, `menu_bar.py`, `Json`, `SmoothWheel`, `table.py`, `host.py`?**
  _High betweenness centrality (0.258) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `ContextManager` (e.g. with `AnimationManager` and `ClickManager`) actually correct?**
  _`ContextManager` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `.__init__` be split into smaller, more focused modules?**
  _Cohesion score 0.13157894736842105 - nodes in this community are weakly interconnected._
- **Why does `Style` connect `Style` to `.lift_button`, `ContextManager`, `._build_stylesheet`, `.brush`, `.apply_theme`, `.theme_family`, `important_buttons/__init__.py`, `.save_theme`, `menu_bar.py`, `_DressedWidgets`, `context_manager.py`, `Overlay`, `SettingsSection`?**
  _High betweenness centrality (0.096) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Style` (e.g. with `ContextManager` and `SettingsSection`) actually correct?**
  _`Style` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `Canvas` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._
- **Why does `ConfigEditor` connect `ConfigEditor` to `.layout_panels`, `.leaf`, `QWidget`, `Rows`, `important_buttons/__init__.py`, `.add_setting_row`, `NoteBrowser`, `WorkspaceSelectPage`, `LayoutEditor`, `widgets/__init__.py`, `WorkspaceSorter`, `.build_menu_bar_section`, `MenuBar`, `FindBar`?**
  _High betweenness centrality (0.070) - this node is a cross-community bridge._