# Graph Report - cybersecurity-game  (2026-12-04)

## Corpus Check
- 313 files · ~274,645 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 32 file(s) not represented in the graph (top: .ino 8, .pcap 5, .pcapng 4)

## Summary
- 4894 nodes · 10235 edges · 254 communities (79 shown, 175 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 508 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e68eea11`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Canvas
- FooterModal
- math
- MetaPacket
- .__init__
- save_layout_as_default.py
- describe.py
- geometry.py
- is_column_available
- Footer
- FilterModal
- Panes
- Dev/Host_API.py
- ToastCard
- ._build_stylesheet
- CornerControls
- NetworkMesh
- bare_icon
- VisualBackground
- SectionCard
- SessionRecorder
- WorkspaceSorter
- Toast
- SettingsSection
- DefenderStatusBuffer
- QWidget
- PacketColumnsModal
- AttackHMI_relay_ramp_attack.py
- FindBar
- App
- Style
- MapBuffer
- .material
- Draw
- ChoiceList
- ConfigEditor
- DockArea
- LocalizationManager
- .save_theme
- config_editor.py
- WifiForm
- pyside6_qtcore
- WifiBaseClass
- HVACChart
- QWidget
- buffer_manager.py
- LayoutEditor
- CombinedTable
- _DressedWidgets
- Preferences
- frame_callback
- HostModal
- Performance
- themes.py
- Wifi
- TabStrip
- Modify
- KeyBinds
- Router
- ModbusBuffer
- FadeIn
- ListZone
- Rows
- .leaf
- Meter
- SlidersForm
- InputManager
- NetworkGraph
- CycleBox
- Camera
- DefenderModbusBuffer
- Constellation
- ArpSpoofer
- FlowLayout
- ContextManager
- SettingsPage
- DragHandle
- wifi_windows.py
- _Dim
- VisualPalette
- .build_tabs
- os
- Draw
- FilterError
- NoteCache
- PauseMenu
- WindowControls
- Camera
- NoteBrowser
- VectorField
- palette_generator.py
- .build_summary
- compile_filter
- WindowEdges
- MaterialEditorPopup
- .display_changed
- SummaryDrawer
- .collect
- Json
- ._draw_text
- ComboColumn
- .fixed_width_wrapper
- _Grip
- ToggleButton
- PacketBuffer
- .__init__
- GrowingButton
- SmoothWheel
- WorkspaceChip
- StripChartBase
- ap_commands.py
- .fill
- QWidget
- SettingsSection
- Overlay
- DeleteWorkspaceDialog
- MenuBar
- Denier
- QRect
- .setText
- DragPayload
- PacketTreeview
- Builder
- menu_bar.py
- Replay
- AnimationManager
- set_text
- WorkspaceSelectPage
- Prod/Host_API.py
- meta_packet.py
- PopupWindow
- MaterialEditor
- Scrollable
- _PollUnpacker
- Process
- TransactionManager
- .connect_to_saved_wifi
- .__init__
- ShiftWheel
- .__init__
- Wifi
- .strip_chart_layout
- PopupEntrance
- SelectColorTheme
- paint_panel
- MainWindow
- Attack
- Master
- Slave
- blurred_shape
- Visual
- Scanlines
- StatusBell
- IP Forwarding
- .integer
- .add_deadspace
- Builder
- Channel
- PageManager
- Install NMap
- .build_description_tab
- NMap Scan Failed
- Wi-Fi Control Unavailable
- WrapLayout
- .save_current_page
- .prepare_page_config
- Toasts
- SettingsOverlayButton
- DropZone
- Loader
- _Chip
- .__init__
- .authored_weights
- Can't Reach the Access Point
- Cyber-ICS Training Platform
- Host Not Found
- ARP Spoof Error
- WindowDrag
- PooledCanvasMixin
- Capture File Error
- .__init__
- DoS Attack Didn't Start
- ._scan_for_networks
- NFQ Error
- No Network Connection
- walk
- Table
- No Wi-Fi Adapter
- Sniffer Didn't Start
- ModalWindow
- hardware/nmap.py
- Wi-Fi Connection Failed
- Scrim
- Network Not Found
- No Saved Connection
- .__init__
- Wi-Fi Is Off
- WinDivert Couldn't Open
- DefenderMapBuffer
- select_background.py
- FileStream
- _OnHide
- to_tree
- important_buttons/__init__.py
- panel
- DenseMesh
- _DrawerLayout
- FlagsForm
- Report
- fade_in
- frame_callback
- from_tree
- HideEffect
- SelectRegisterPreset
- TitleMenu
- PreferencesData
- CheckboxOverlay

## God Nodes (most connected - your core abstractions)
1. `ContextManager` - 140 edges
2. `ImportantButton` - 110 edges
3. `Style` - 106 edges
4. `Overlay` - 82 edges
5. `ConfigEditor` - 62 edges
6. `BaseForm` - 62 edges
7. `MetaPacket` - 57 edges
8. `Footer` - 57 edges
9. `MenuBar` - 56 edges
10. `DockArea` - 54 edges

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

## Communities (254 total, 175 thin omitted)

### Community 0 - "Canvas"
Cohesion: 0.08
Nodes (4): Canvas, frame_callback(), sprite(), sprite_enabled()

### Community 2 - "math"
Cohesion: 0.14
Nodes (6): draw_vessel(), paint_abyss(), paint_noise_gradient(), paint_plasma(), _paint_through(), value_noise()

### Community 4 - ".__init__"
Cohesion: 0.12
Nodes (3): _FollowResize, global_buttons(), _RightZoneRoom

### Community 7 - "save_layout_as_default.py"
Cohesion: 0.11
Nodes (5): _SaveLayoutAsDefault, SaveLayoutShapeAsDefault, SaveLayoutWeightsAsDefault, ShowHelpMessage, message()

### Community 8 - "describe.py"
Cohesion: 0.06
Nodes (31): dhcp_type(), dns_answers(), dns_question(), endpoints(), frame_kind(), handshake_message(), info(), is_dot11_control() (+23 more)

### Community 9 - "geometry.py"
Cohesion: 0.13
Nodes (6): apply_scale_about(), get_arc_points(), get_bearing(), rotate(), scale(), translate()

### Community 11 - "is_column_available"
Cohesion: 0.16
Nodes (5): column_position(), is_column_available(), shown_columns(), tray_columns(), SavePacketColumnsAsDefault

### Community 13 - "FilterModal"
Cohesion: 0.08
Nodes (3): FilterModal, label_key(), value_key()

### Community 14 - "Panes"
Cohesion: 0.10
Nodes (3): _SashCorners, _SashLight, Panes

### Community 15 - "Dev/Host_API.py"
Cohesion: 0.22
Nodes (8): api_data(), dashboard(), _parse_packet(), receive_data(), send_command(), set_encryption(), set_target(), status()

### Community 16 - "ToastCard"
Cohesion: 0.12
Nodes (3): NoticeContent, _Swallowed, ToastCard

### Community 18 - "CornerControls"
Cohesion: 0.16
Nodes (3): CornerControls, draw_window_bar_line(), _Strip

### Community 22 - "SectionCard"
Cohesion: 0.11
Nodes (4): NewWorkspaceDialog, RenameWorkspaceDialog, workspace_name_problems(), SectionCard

### Community 23 - "SessionRecorder"
Cohesion: 0.06
Nodes (12): action(), decode(), dumps(), header(), mark(), packet(), packet_from_meta(), poll() (+4 more)

### Community 26 - "SettingsSection"
Cohesion: 0.09
Nodes (7): copy(), checked_value(), is_checked(), SettingsSection, save(), save(), on_change()

### Community 28 - "QWidget"
Cohesion: 0.11
Nodes (3): is_switch(), SettingCell, TopLayout

### Community 29 - "PacketColumnsModal"
Cohesion: 0.13
Nodes (4): RowZone, column_category(), PacketColumnsModal, autosave()

### Community 31 - "FindBar"
Cohesion: 0.09
Nodes (3): FindBar, walk(), FindField

### Community 32 - "App"
Cohesion: 0.12
Nodes (5): App, covered(), settle(), uncovered(), __getattr__()

### Community 42 - "config_editor.py"
Cohesion: 0.06
Nodes (21): conjugate(), empty_state(), join_pair(), quote(), split_pair(), to_state(), unquote(), delete_workspace() (+13 more)

### Community 43 - "WifiForm"
Cohesion: 0.11
Nodes (4): set_enabled(), set_read_only(), set_text(), WifiForm

### Community 44 - "pyside6_qtcore"
Cohesion: 0.07
Nodes (5): CallbackRegistry, _is_global(), tooltip(), ButtonModal, MarkdownModal

### Community 46 - "HVACChart"
Cohesion: 0.10
Nodes (4): DefenderHVACChart, follow_theme(), HVACChart, SniffedHVACChart

### Community 47 - "QWidget"
Cohesion: 0.06
Nodes (6): _LentPlaceholder, paint_mark(), PeekArrow, _SideStrip, _SideTitle, TabbedPane

### Community 48 - "buffer_manager.py"
Cohesion: 0.07
Nodes (5): Buffer, StatusBuffer, MetaStatus, Notice, read()

### Community 50 - "CombinedTable"
Cohesion: 0.06
Nodes (6): VariableModal, autosave(), reset_all(), CombinedTable, entry(), MitmTable

### Community 51 - "_DressedWidgets"
Cohesion: 0.11
Nodes (3): _DressedWidgets, _StyledComboItems, StyleSignals

### Community 54 - "frame_callback"
Cohesion: 0.15
Nodes (9): _edge_distance(), display_name(), draw_arrow(), draw_chip(), draw_label(), frame_callback(), label_size(), place() (+1 more)

### Community 55 - "HostModal"
Cohesion: 0.12
Nodes (6): EditNetworkHosts, HostModal, autosave(), autosave(), reset_all(), shown()

### Community 57 - "themes.py"
Cohesion: 0.15
Nodes (9): button_radius(), is_hex(), _old_palette(), read_gradient(), read_theme(), resolve_materials(), shade(), style_setting() (+1 more)

### Community 58 - "Wifi"
Cohesion: 0.11
Nodes (6): _list_item(), Wifi, finish(), on_notification(), on_notification(), WLAN_CONNECTION_PARAMETERS

### Community 64 - "FadeIn"
Cohesion: 0.14
Nodes (3): DesktopFade, FadeIn, FadeOut

### Community 67 - ".leaf"
Cohesion: 0.13
Nodes (3): add(), click(), sync()

### Community 69 - "SlidersForm"
Cohesion: 0.12
Nodes (5): push_submarine_settings(), submarine_settings_synced(), ShiftWheelSlider, SlidersForm, slider_callback()

### Community 80 - "ContextManager"
Cohesion: 0.06
Nodes (31): ContextManager, DefenderWorldMap, House, NetworkDiagramCanvas, StripChart, WorldMap, form_order(), BaseForm (+23 more)

### Community 83 - "wifi_windows.py"
Cohesion: 0.12
Nodes (16): DOT11_SSID, GUID, _guid_bytes(), WLAN_ASSOCIATION_ATTRIBUTES, WLAN_AVAILABLE_NETWORK, WLAN_AVAILABLE_NETWORK_LIST, WLAN_CONNECTION_ATTRIBUTES, WLAN_CONNECTION_NOTIFICATION_DATA (+8 more)

### Community 85 - "_Dim"
Cohesion: 0.14
Nodes (3): _Dim, _Drawer, _FollowResize

### Community 88 - "os"
Cohesion: 0.14
Nodes (3): flush(), flush_all(), run()

### Community 90 - "FilterError"
Cohesion: 0.18
Nodes (7): Field, FilterError, normal_value(), parse(), Parser, split_outside_quotes(), tokenize()

### Community 94 - "WindowControls"
Cohesion: 0.14
Nodes (3): SquareButtons, toggle_maximized(), WindowControls

### Community 96 - "Camera"
Cohesion: 0.10
Nodes (6): affine(), Camera, padded_fit_uniform(), padded_fit_uniform_reverse(), zoom_and_pan(), zoom_and_pan_reverse()

### Community 99 - "palette_generator.py"
Cohesion: 0.24
Nodes (9): _at_lightness(), borders(), contrast(), generate(), _hex(), _hls(), inset(), lightness() (+1 more)

### Community 101 - "compile_filter"
Cohesion: 0.16
Nodes (8): compile_filter(), build(), between(), side(), end(), end_matches(), nickname(), is_broadcast()

### Community 112 - "_Grip"
Cohesion: 0.15
Nodes (3): _Grip, _SashGrip, _ShadowWatch

### Community 113 - "ToggleButton"
Cohesion: 0.05
Nodes (8): ToggleButton, PausePacketConsole, StreamIncomingPacketsToMcap, ToggleDebugLabels, ToggleFullscreen, ToggleLightDarkMode, ToggleNetworkGraphRingView, ToggleStripChartAutoFit

### Community 119 - "WorkspaceChip"
Cohesion: 0.16
Nodes (3): CategoryChip, checkbox(), WorkspaceChip

### Community 121 - "ap_commands.py"
Cohesion: 0.11
Nodes (19): ap_tunnel_enabled(), ap_tunnel_key(), encryption_enabled(), encryption_key(), hvac_kalman_enabled(), _hvac_send(), kalman_enabled(), push_hvac_settings() (+11 more)

### Community 122 - ".fill"
Cohesion: 0.23
Nodes (9): page_tokens(), build_nav(), go(), on_filter(), refresh(), render(), shown(), start() (+1 more)

### Community 123 - "QWidget"
Cohesion: 0.17
Nodes (3): Layer, PageTransition, TransitionOverlay

### Community 127 - "DeleteWorkspaceDialog"
Cohesion: 0.14
Nodes (4): DeleteWorkspaceDialog, delete(), create(), rename()

### Community 135 - "menu_bar.py"
Cohesion: 0.07
Nodes (12): bar_inset(), minimized_thickness(), ButtonGroup, offered_sections(), RefreshCurrentPage, ToggleBookmark, RefreshAndCloseOverlay, bar_button_height() (+4 more)

### Community 137 - "AnimationManager"
Cohesion: 0.07
Nodes (3): AnimationManager, ClickManager, _GlobalClickFilter

### Community 141 - "Prod/Host_API.py"
Cohesion: 0.21
Nodes (7): api_data(), dashboard(), _parse_packet(), receive_data(), send_command(), set_encryption(), status()

### Community 142 - "meta_packet.py"
Cohesion: 0.07
Nodes (4): _resolve_local_mac(), NetFilterQueueBaseClass, NetFilterQueue, NetFilterQueue

### Community 148 - "Process"
Cohesion: 0.05
Nodes (4): APPoller, Sniffer, ProcessManager, Process

### Community 150 - ".connect_to_saved_wifi"
Cohesion: 0.23
Nodes (4): finish(), on_activated(), on_state_changed(), on_timeout()

### Community 151 - ".__init__"
Cohesion: 0.20
Nodes (3): kind_color(), sheet(), session_stamp()

### Community 155 - "Wifi"
Cohesion: 0.11
Nodes (3): _in_nm_context(), Wifi, cached()

### Community 156 - ".strip_chart_layout"
Cohesion: 0.18
Nodes (6): choose_time_step(), decimals_for_step(), format_max_decimals(), format_tick(), nice_number(), nice_ticks()

### Community 159 - "paint_panel"
Cohesion: 0.10
Nodes (3): _Peek, paint_panel(), surface_shadow()

### Community 161 - "Attack"
Cohesion: 0.18
Nodes (3): Attack, PreAttack, toggle_IP_Forward

### Community 169 - "IP Forwarding"
Cohesion: 0.40
Nodes (4): IP Forwarding, Linux, macOS / other systems, Windows

### Community 176 - "Install NMap"
Cohesion: 0.50
Nodes (3): Fix, Install NMap, Still not found?

### Community 179 - "NMap Scan Failed"
Cohesion: 0.50
Nodes (3): Common causes, NMap Scan Failed, Then

### Community 180 - "Wi-Fi Control Unavailable"
Cohesion: 0.50
Nodes (3): Linux, Wi-Fi Control Unavailable, Windows

### Community 187 - "SettingsOverlayButton"
Cohesion: 0.16
Nodes (4): EditModelStyle, EditStripChartStyle, EditWorkspaceAvailability, SettingsOverlayButton

### Community 193 - ".authored_weights"
Cohesion: 0.33
Nodes (3): valid(), walk(), walk()

### Community 196 - "Cyber-ICS Training Platform"
Cohesion: 0.22
Nodes (6): graphify, Cyber-ICS Training Platform, Intended use, Prebuilt Windows exe, Repository layout, The game lives in [`game/`](game/)

### Community 204 - "._scan_for_networks"
Cohesion: 0.36
Nodes (4): finish(), on_last_scan_changed(), on_scanned(), on_timeout()

### Community 208 - "walk"
Cohesion: 0.09
Nodes (13): add_tab(), visit(), drain_evenly(), find(), is_split(), move_panel(), new_id(), normalize() (+5 more)

### Community 209 - "Table"
Cohesion: 0.29
Nodes (4): Table, fill_order(), key(), spread_order()

### Community 214 - "hardware/nmap.py"
Cohesion: 0.08
Nodes (5): build_name(), main(), write_build_info(), BuildInfo, git()

### Community 225 - "FileStream"
Cohesion: 0.10
Nodes (3): _dialog_parent(), file_dialog(), FileStream

### Community 229 - "important_buttons/__init__.py"
Cohesion: 0.02
Nodes (39): AbortAllNetworkActions, ImportantButton, open_in_browser(), ClearAllCapturedBufferData, ClearModbusAndModelData, ClearNetworkHosts, ClearPacketConsole, ClearSavedWorkspaceInputs (+31 more)

### Community 235 - "Report"
Cohesion: 0.08
Nodes (7): Report, NMapper, InterfaceManager, job(), _escape(), clicked(), open_notice()

### Community 240 - "frame_callback"
Cohesion: 0.67
Nodes (3): frame_callback(), sprite(), sprite_enabled()

### Community 241 - "from_tree"
Cohesion: 0.50
Nodes (3): from_tree(), split(), leaf()

### Community 247 - "TitleMenu"
Cohesion: 0.15
Nodes (3): TitlePage, TitleFooter, TitleMenu

### Community 251 - "CheckboxOverlay"
Cohesion: 0.09
Nodes (7): PanelButton, CheckboxOverlay, ChooseShownDefenderFlagForms, ChooseShownDefenderModbusForms, ChooseShownModbusTableForms, ChooseShownNetworkActionForms, ChooseShownPacketConsoleColumns

## Knowledge Gaps
- **175 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ContextManager` connect `ContextManager` to `math`, `.setText`, `menu_bar.py`, `save_layout_as_default.py`, `AnimationManager`, `Process`, `ShiftWheel`, `Style`, `LocalizationManager`, `config_editor.py`, `.start_session`, `pyside6_qtcore`, `PageManager`, `buffer_manager.py`, `Preferences`, `Performance`, `Toasts`, `KeyBinds`, `Router`, `InputManager`, `.discover`, `important_buttons/__init__.py`, `Json`, `SmoothWheel`, `CheckboxOverlay`?**
  _High betweenness centrality (0.263) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `ContextManager` (e.g. with `AnimationManager` and `ClickManager`) actually correct?**
  _`ContextManager` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `Canvas` be split into smaller, more focused modules?**
  _Cohesion score 0.08387096774193549 - nodes in this community are weakly interconnected._
- **Why does `Style` connect `Style` to `.material`, `.setText`, `important_buttons/__init__.py`, `.theme_family`, `menu_bar.py`, `.save_theme`, `.lift_button`, `.start_session`, `pyside6_qtcore`, `.preset_name`, `ContextManager`, `._build_stylesheet`, `.overlay_shadow`, `_DressedWidgets`, `.texture_brush`, `SettingsSection`, `Overlay`?**
  _High betweenness centrality (0.091) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Style` (e.g. with `ContextManager` and `SettingsSection`) actually correct?**
  _`Style` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `FooterModal` be split into smaller, more focused modules?**
  _Cohesion score 0.10476190476190476 - nodes in this community are weakly interconnected._
- **Why does `Draw` connect `Draw` to `Canvas`, `Camera`, `._draw_text`, `ContextManager`, `.circle`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._