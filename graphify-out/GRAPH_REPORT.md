# Graph Report - cybersecurity-game  (2026-12-03)

## Corpus Check
- 343 files · ~288,370 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 32 file(s) not represented in the graph (top: .ino 8, .pcap 5, .pcapng 4)

## Summary
- 5142 nodes · 10554 edges · 257 communities (82 shown, 175 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 524 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7e078e29`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Canvas
- important_buttons/__init__.py
- MetaPacket
- style.py
- ProcessManager
- Wifi
- confirm_dialog
- describe.py
- math
- walk
- Replay
- Footer
- FilterModal
- Panes
- ap_commands.py
- ToastCard
- _base_button.py
- PacketTreeview
- NetworkMesh
- PacketBuffer
- VisualBackground
- .build_summary
- SessionRecorder
- WorkspaceSorter
- Toast
- SettingsSection
- APConnectForm
- ThemeEditorPage
- PacketColumnsModal
- AttackHMI_relay_ramp_attack.py
- FindBar
- Kernel
- time
- ._build_stylesheet
- .apply_theme
- ConfigEditor
- docking.py
- LocalizationManager
- config_editor.py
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
- wifi_windows.py
- TabStrip
- Modify
- KeyBinds
- ModbusBuffer
- FadeIn
- .collect
- Rows
- .leaf
- Meter
- SlidersForm
- InputManager
- Attack
- CycleBox
- themes.py
- Camera
- buffer_manager.py
- Constellation
- App
- PageManager
- FlowLayout
- Overlay
- launch.py
- DragHandle
- VariableModal
- PrivilegedHelper
- VisualPalette
- Scanlines
- server.py
- Draw
- transformations.py
- ChoiceList
- PauseMenu
- BaseForm
- WaveGrid
- Toasts
- Camera
- save_columns_as_default.py
- VectorField
- palette_generator.py
- WorkspaceChip
- compile_filter
- DockArea
- menu_bar.py
- NoteBrowser
- SummaryDrawer
- Json
- ._draw_text
- ComboColumn
- Router
- _Grip
- WrapLayout
- SectionCard
- ArpSpoofer
- FlagsForm
- SmoothWheel
- StripChartBase
- APPoller
- .fill
- QWidget
- _Dim
- .columnconfigure
- PopupEntrance
- _Proxy
- MetaStatus
- WindowEdges
- .refresh_usage
- .connect_to_saved_wifi
- .add_setting_row
- Report
- Builder
- SettingsSection
- Builder
- ClickManager
- GrowingButton
- .__init__
- ToggleLightDarkMode
- MitmTable
- NetFilterQueue
- PopupWindow
- ListZone
- .add_deadspace
- .integer
- defender_flag_panel/forms/kalman.py
- Denier
- widgets/__init__.py
- kind_color
- ShiftWheel
- Draw
- _in_nm_context
- StripChartLayout
- MenuBar
- SelectBackground
- paint_panel
- MainWindow
- CornerControls
- Master
- Slave
- NativeFrame
- Visual
- AnimationManager
- Kalman
- IP Forwarding
- WindowDrag
- Map
- CallbackRegistry
- Builder
- NewWorkspaceDialog
- .new_tab
- Install NMap
- Loader
- NMap Scan Failed
- Wi-Fi Control Unavailable
- WindowControls
- .save_current_page
- .prepare_page_config
- .get_available_networks
- SettingsOverlayButton
- DropZone
- router.py
- ToggleButton
- .__init__
- .authored_weights
- DragPayload
- Can't Reach the Access Point
- StatusBell
- Host Not Found
- ARP Spoof Error
- PooledCanvasMixin
- Capture File Error
- DoS Attack Didn't Start
- ._scan_for_networks
- NFQ Error
- Builder
- No Network Connection
- QRect
- Table
- No Wi-Fi Adapter
- Sniffer Didn't Start
- .__init__
- threading
- Wi-Fi Connection Failed
- Network Not Found
- No Saved Connection
- NoteCache
- quit_application.py
- Wi-Fi Is Off
- WinDivert Couldn't Open
- FileStream
- draw_window_bar_line
- NetFilterQueue
- ContextManager
- .__init__
- _Gaps
- ImportantButton
- SelectRegisterPreset
- ConfigureThisWorkspace
- InterfaceManager
- Telemetry
- NMapper
- EditBackgroundChoices
- Proximity
- _Drawer
- .build_description_tab
- LinkToPage
- open_favorite_page.py
- table.py
- window_bar_button_height
- .__init__
- DenseMesh
- KalmanForm

## God Nodes (most connected - your core abstractions)
1. `ContextManager` - 147 edges
2. `Style` - 123 edges
3. `ImportantButton` - 116 edges
4. `Overlay` - 85 edges
5. `MenuBar` - 67 edges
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
- 4-file cycle: `game/src/__init__.py -> game/src/app_core/app.py -> game/src/app_core/router.py -> game/src/pages/theme_editor.py -> game/src/__init__.py`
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

## Communities (257 total, 175 thin omitted)

### Community 1 - "Canvas"
Cohesion: 0.12
Nodes (4): Canvas, DefenderWorldMap, House, WorldMap

### Community 2 - "important_buttons/__init__.py"
Cohesion: 0.06
Nodes (13): AbortAllNetworkActions, PanelButton, CheckboxOverlay, ChooseShownDefenderFlagForms, ChooseShownDefenderModbusForms, ChooseShownModbusTableForms, ChooseShownNetworkActionForms, ClearPacketConsole (+5 more)

### Community 3 - "MetaPacket"
Cohesion: 0.06
Nodes (4): Channel, Transaction, TransactionManager, MetaPacket

### Community 7 - "confirm_dialog"
Cohesion: 0.06
Nodes (10): ClearSavedWorkspaceInputs, DeleteAllUserData, DeleteAllWorkspaceSavedData, RefreshCurrentPage, ResetCurrentPageToDefaults, ResetSavedWorkspaceLayout, EditWorkspaceAvailability, RefreshAndCloseOverlay (+2 more)

### Community 8 - "describe.py"
Cohesion: 0.07
Nodes (30): dhcp_type(), dns_answers(), dns_question(), endpoints(), frame_kind(), handshake_message(), info(), is_dot11_control() (+22 more)

### Community 9 - "math"
Cohesion: 0.06
Nodes (16): draw_vessel(), gradient_points(), apply_scale_about(), get_arc_points(), get_bearing(), rotate(), scale(), translate() (+8 more)

### Community 10 - "walk"
Cohesion: 0.11
Nodes (6): visit(), drain_evenly(), is_split(), tidy(), panel_ids(), walk()

### Community 12 - "Footer"
Cohesion: 0.07
Nodes (7): _FollowResize, Footer, on_off(), on_off(), _Quiet, set_text(), tooltip()

### Community 13 - "FilterModal"
Cohesion: 0.08
Nodes (3): FilterModal, label_key(), value_key()

### Community 14 - "Panes"
Cohesion: 0.10
Nodes (3): _SashCorners, _SashLight, Panes

### Community 15 - "ap_commands.py"
Cohesion: 0.07
Nodes (33): api_data(), dashboard(), _parse_packet(), receive_data(), send_command(), set_encryption(), set_target(), status() (+25 more)

### Community 16 - "ToastCard"
Cohesion: 0.14
Nodes (3): NoticeContent, _Swallowed, ToastCard

### Community 17 - "_base_button.py"
Cohesion: 0.07
Nodes (9): open_in_browser(), ImportThemes, OpenAccessPointConfigInBrowser, OpenProjectRepository, ReportAnIssue, OpenSettingsPage, OpenThemeEditor, OpenWorkspaceEditor (+1 more)

### Community 20 - "PacketBuffer"
Cohesion: 0.06
Nodes (4): _default_gateway_ip(), _is_global(), NetworkGraph, PacketBuffer

### Community 21 - "VisualBackground"
Cohesion: 0.05
Nodes (6): paint_abyss(), paint_noise_gradient(), paint_plasma(), _paint_through(), value_noise(), VisualBackground

### Community 23 - "SessionRecorder"
Cohesion: 0.06
Nodes (3): RecordFilter, RetentionPolicy, SessionRecorder

### Community 24 - "WorkspaceSorter"
Cohesion: 0.10
Nodes (4): WorkspaceSorter, delete(), create(), rename()

### Community 26 - "SettingsSection"
Cohesion: 0.09
Nodes (6): checked_value(), is_checked(), SettingsSection, save(), save(), on_change()

### Community 28 - "ThemeEditorPage"
Cohesion: 0.05
Nodes (4): LookOnly, MaterialEditor, preview(), ThemeEditorPage

### Community 29 - "PacketColumnsModal"
Cohesion: 0.12
Nodes (5): RowZone, column_category(), is_column_available(), PacketColumnsModal, autosave()

### Community 31 - "FindBar"
Cohesion: 0.09
Nodes (3): FindBar, walk(), FindField

### Community 33 - "time"
Cohesion: 0.10
Nodes (11): random_spline_path(), link_of(), action(), decode(), dumps(), header(), mark(), packet() (+3 more)

### Community 35 - "._build_stylesheet"
Cohesion: 0.07
Nodes (3): at_opacity(), shaded(), face()

### Community 39 - "docking.py"
Cohesion: 0.16
Nodes (12): add_tab(), find(), from_tree(), split(), leaf(), move_panel(), new_id(), normalize() (+4 more)

### Community 42 - "config_editor.py"
Cohesion: 0.13
Nodes (12): conjugate(), quote(), delete_workspace(), drop_unused_labels(), make_workspace(), relist_workspace(), rename_workspace(), workspace_folder() (+4 more)

### Community 43 - "WifiForm"
Cohesion: 0.11
Nodes (4): set_enabled(), set_read_only(), set_text(), WifiForm

### Community 46 - "HVACChart"
Cohesion: 0.08
Nodes (4): DefenderHVACChart, follow_theme(), HVACChart, SniffedHVACChart

### Community 47 - "QWidget"
Cohesion: 0.06
Nodes (8): bar_inset(), _LentPlaceholder, minimized_thickness(), paint_mark(), PeekArrow, _SideStrip, _SideTitle, TabbedPane

### Community 53 - "packet_filter.py"
Cohesion: 0.13
Nodes (11): empty_state(), Field, FilterError, join_pair(), normal_value(), parse(), Parser, split_outside_quotes() (+3 more)

### Community 54 - "frame_callback"
Cohesion: 0.15
Nodes (9): _edge_distance(), display_name(), draw_arrow(), draw_chip(), draw_label(), frame_callback(), label_size(), place() (+1 more)

### Community 55 - "HostModal"
Cohesion: 0.16
Nodes (5): HostModal, autosave(), autosave(), reset_all(), shown()

### Community 58 - "wifi_windows.py"
Cohesion: 0.06
Nodes (22): DOT11_SSID, GUID, _guid_bytes(), _list_item(), Wifi, finish(), on_notification(), on_notification() (+14 more)

### Community 63 - "ModbusBuffer"
Cohesion: 0.06
Nodes (3): HouseBuffer, ModbusBuffer, MapBuffer

### Community 64 - "FadeIn"
Cohesion: 0.12
Nodes (6): DesktopFade, FadeIn, covered(), settle(), uncovered(), FadeOut

### Community 65 - ".collect"
Cohesion: 0.15
Nodes (3): read(), remove_nested(), set_nested()

### Community 67 - ".leaf"
Cohesion: 0.13
Nodes (3): add(), click(), sync()

### Community 69 - "SlidersForm"
Cohesion: 0.14
Nodes (3): ShiftWheelSlider, SlidersForm, slider_callback()

### Community 71 - "Attack"
Cohesion: 0.18
Nodes (3): Attack, PreAttack, toggle_IP_Forward

### Community 73 - "themes.py"
Cohesion: 0.11
Nodes (11): button_radius(), is_hex(), mode_info(), _old_palette(), read_gradient(), read_theme(), resolve_materials(), shade() (+3 more)

### Community 75 - "buffer_manager.py"
Cohesion: 0.04
Nodes (6): DefenderMapBuffer, DefenderModbusBuffer, APCommand, DefenderStatusBuffer, _resolve_local_mac(), _PollUnpacker

### Community 81 - "launch.py"
Cohesion: 0.07
Nodes (18): graphify, build_name(), main(), write_build_info(), BuildInfo, git(), HelperHandle, _PopenHandle (+10 more)

### Community 84 - "VariableModal"
Cohesion: 0.20
Nodes (3): VariableModal, autosave(), reset_all()

### Community 88 - "server.py"
Cohesion: 0.08
Nodes (11): Sniffer, build_capability(), _Echo, _BufferShim, _ContextStub, _dispatch(), run(), flusher() (+3 more)

### Community 90 - "transformations.py"
Cohesion: 0.16
Nodes (7): canvas_fit(), padded_fit(), padded_fit_uniform(), zoom_and_pan(), affine(), padded_fit_uniform(), padded_fit_uniform_reverse()

### Community 93 - "BaseForm"
Cohesion: 0.03
Nodes (10): BaseForm, ElidingLabel, ModeForm, APTunnelForm, ArpForm, DosForm, EncryptionForm, NFQForm (+2 more)

### Community 97 - "save_columns_as_default.py"
Cohesion: 0.08
Nodes (8): column_position(), tray_columns(), SavePacketColumnsAsDefault, _SaveLayoutAsDefault, SaveLayoutShapeAsDefault, SaveLayoutWeightsAsDefault, ShowHelpMessage, message()

### Community 99 - "palette_generator.py"
Cohesion: 0.24
Nodes (9): _at_lightness(), borders(), contrast(), generate(), _hex(), _hls(), inset(), lightness() (+1 more)

### Community 100 - "WorkspaceChip"
Cohesion: 0.16
Nodes (3): CategoryChip, checkbox(), WorkspaceChip

### Community 101 - "compile_filter"
Cohesion: 0.14
Nodes (9): compile_filter(), build(), between(), side(), end(), end_matches(), nickname(), is_broadcast() (+1 more)

### Community 105 - "menu_bar.py"
Cohesion: 0.04
Nodes (12): ButtonGroup, offered_sections(), GoBackToPreviousPage, GoForwardToNextPage, OpenPauseMenu, bare_icon(), _FollowResize, global_buttons() (+4 more)

### Community 108 - "Json"
Cohesion: 0.08
Nodes (4): Json, _dialog_parent(), file_dialog(), Paths

### Community 112 - "_Grip"
Cohesion: 0.15
Nodes (3): _Grip, _SashGrip, _ShadowWatch

### Community 116 - "FlagsForm"
Cohesion: 0.24
Nodes (3): FlagsForm, HVACFlagsForm, SubmarineFlagsForm

### Community 122 - ".fill"
Cohesion: 0.23
Nodes (9): page_tokens(), build_nav(), go(), on_filter(), refresh(), render(), shown(), start() (+1 more)

### Community 123 - "QWidget"
Cohesion: 0.13
Nodes (4): HideEffect, Layer, PageTransition, TransitionOverlay

### Community 124 - "_Dim"
Cohesion: 0.15
Nodes (3): _Dim, _FollowResize, _OnHide

### Community 128 - "MetaStatus"
Cohesion: 0.10
Nodes (3): StatusBuffer, MetaStatus, Notice

### Community 131 - ".connect_to_saved_wifi"
Cohesion: 0.33
Nodes (4): finish(), on_activated(), on_state_changed(), on_timeout()

### Community 138 - "GrowingButton"
Cohesion: 0.09
Nodes (3): TitleFooter, GrowingButton, TitleMenu

### Community 143 - "PopupWindow"
Cohesion: 0.06
Nodes (4): MaterialEditorPopup, ModalWindow, PopupWindow, Scrim

### Community 147 - "defender_flag_panel/forms/kalman.py"
Cohesion: 0.23
Nodes (3): HVACKalmanToggleForm, KalmanToggleForm, SubmarineKalmanToggleForm

### Community 150 - "widgets/__init__.py"
Cohesion: 0.04
Nodes (16): NetworkDiagramCanvas, StripChart, form_order(), Scrollable, TextArea, panel(), HVACSlidersForm, SubmarineSlidersForm (+8 more)

### Community 151 - "kind_color"
Cohesion: 0.11
Nodes (7): status(), _escape(), kind_color(), clicked(), sheet(), open_notice(), session_stamp()

### Community 159 - "paint_panel"
Cohesion: 0.10
Nodes (3): _Peek, paint_panel(), surface_shadow()

### Community 169 - "IP Forwarding"
Cohesion: 0.40
Nodes (4): IP Forwarding, Linux, macOS / other systems, Windows

### Community 170 - "WindowDrag"
Cohesion: 0.16
Nodes (3): SquareButtons, toggle_maximized(), WindowDrag

### Community 174 - "NewWorkspaceDialog"
Cohesion: 0.13
Nodes (3): DeleteWorkspaceDialog, NewWorkspaceDialog, RenameWorkspaceDialog

### Community 176 - "Install NMap"
Cohesion: 0.50
Nodes (3): Fix, Install NMap, Still not found?

### Community 179 - "NMap Scan Failed"
Cohesion: 0.50
Nodes (3): Common causes, NMap Scan Failed, Then

### Community 180 - "Wi-Fi Control Unavailable"
Cohesion: 0.50
Nodes (3): Linux, Wi-Fi Control Unavailable, Windows

### Community 189 - "router.py"
Cohesion: 0.08
Nodes (10): BoatMotion, Sprites, Triangle, Visuals, TitlePage, WorkspaceSelectPage, WorkspacePage, NotFound (+2 more)

### Community 190 - "ToggleButton"
Cohesion: 0.04
Nodes (9): ToggleButton, PausePacketConsole, SetCurrentPageAsFavorite, ToggleBookmark, StreamIncomingPacketsToMcap, ToggleDebugLabels, ToggleFullscreen, ToggleNetworkGraphRingView (+1 more)

### Community 192 - ".__init__"
Cohesion: 0.33
Nodes (3): frame_callback(), sprite(), sprite_enabled()

### Community 193 - ".authored_weights"
Cohesion: 0.33
Nodes (3): valid(), walk(), walk()

### Community 204 - "._scan_for_networks"
Cohesion: 0.36
Nodes (4): finish(), on_last_scan_changed(), on_scanned(), on_timeout()

### Community 208 - "QRect"
Cohesion: 0.08
Nodes (3): _Chip, _DropPreview, DropTarget

### Community 209 - "Table"
Cohesion: 0.29
Nodes (4): Table, fill_order(), key(), spread_order()

### Community 213 - ".__init__"
Cohesion: 0.33
Nodes (3): frame_callback(), sprite(), sprite_enabled()

### Community 214 - "threading"
Cohesion: 0.05
Nodes (6): flush(), flush_all(), run(), Buffer, NetFilterQueueBaseClass, Process

### Community 226 - "ContextManager"
Cohesion: 0.07
Nodes (8): ContextManager, shown_columns(), EditModelStyle, EditStripChartStyle, window_bar_height(), window_bar_room(), ButtonModal, MarkdownModal

### Community 229 - "ImportantButton"
Cohesion: 0.04
Nodes (13): ImportantButton, ClearAllCapturedBufferData, ClearModbusAndModelData, ClearNetworkHosts, EditModbusRegisterDisplay, EditNetworkHosts, LoadPcapIntoPacketBuffer, LoadSettingsPresetFile (+5 more)

### Community 248 - "table.py"
Cohesion: 0.33
Nodes (3): align_decimals(), format_number(), fraction_width()

## Knowledge Gaps
- **40 isolated node(s):** `DOT11_SSID`, `WLAN_INTERFACE_INFO`, `WLAN_INTERFACE_INFO_LIST`, `WLAN_AVAILABLE_NETWORK`, `WLAN_AVAILABLE_NETWORK_LIST` (+35 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2121 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **175 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ContextManager` connect `ContextManager` to `important_buttons/__init__.py`, `style.py`, `ProcessManager`, `confirm_dialog`, `ClickManager`, `_base_button.py`, `defender_flag_panel/forms/kalman.py`, `PacketBuffer`, `widgets/__init__.py`, `ShiftWheel`, `time`, `AnimationManager`, `docking.py`, `LocalizationManager`, `config_editor.py`, `Style`, `Preferences`, `Performance`, `router.py`, `KeyBinds`, `InputManager`, `buffer_manager.py`, `PageManager`, `threading`, `quit_application.py`, `Toasts`, `save_columns_as_default.py`, `.start_session`, `ConfigureThisWorkspace`, `menu_bar.py`, `.reload_preferences`, `Json`, `Router`, `SmoothWheel`, `LinkToPage`, `open_favorite_page.py`, `table.py`?**
  _High betweenness centrality (0.253) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `ContextManager` (e.g. with `AnimationManager` and `ClickManager`) actually correct?**
  _`ContextManager` has 16 INFERRED edges - model-reasoned connections that need verification._
- **What connects `DOT11_SSID`, `WLAN_INTERFACE_INFO`, `WLAN_INTERFACE_INFO_LIST` to the rest of the system?**
  _40 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Canvas` be split into smaller, more focused modules?**
  _Cohesion score 0.11764705882352941 - nodes in this community are weakly interconnected._
- **Why does `Style` connect `Style` to `ContextManager`, `._build_stylesheet`, `style.py`, `.apply_theme`, `.brush`, `.start_session`, `.theme_family`, `menu_bar.py`, `Overlay`, `_base_button.py`, `_DressedWidgets`, `open_favorite_page.py`, `SettingsSection`?**
  _High betweenness centrality (0.090) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Style` (e.g. with `ContextManager` and `SettingsSection`) actually correct?**
  _`Style` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `important_buttons/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.057912457912457915 - nodes in this community are weakly interconnected._