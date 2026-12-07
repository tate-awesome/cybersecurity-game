# Graph Report - cybersecurity-game  (2026-12-06)

## Corpus Check
- 350 files · ~284,834 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 32 file(s) not represented in the graph (top: .ino 8, .pcap 5, .pcapng 4)

## Summary
- 5132 nodes · 10567 edges · 271 communities (92 shown, 179 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 519 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7a9b6833`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Canvas
- .card
- VisualPalette
- MetaPacket
- _SaveLayoutAsDefault
- describe.py
- geometry.py
- _ZoomButton
- Footer
- FilterModal
- Panes
- Dev/Host_API.py
- MetaStatus
- ._build_stylesheet
- time
- NetworkMesh
- background.py
- VisualBackground
- WrapLayout
- SessionRecorder
- WorkspaceSorter
- Toast
- SettingsSection
- DefenderStatusBuffer
- .new_tab
- PacketColumnsModal
- AttackHMI_relay_ramp_attack.py
- FindBar
- app.py
- Process
- GuideModal
- Draw
- Style
- ConfigEditor
- _Peek
- LocalizationManager
- config_editor.py
- WifiForm
- CornerControls
- WifiBaseClass
- HVACChart
- QWidget
- Buffer
- LayoutEditor
- CombinedTable
- _DressedWidgets
- Preferences
- Overlay
- frame_callback
- VariableModal
- Performance
- style.py
- Wifi
- TabStrip
- Modify
- KeyBinds
- Router
- FadeOut
- KalmanToggleForm
- Rows
- .leaf
- Meter
- SlidersForm
- InputManager
- PacketBuffer
- CycleBox
- Camera
- DefenderModbusBuffer
- Constellation
- ArpSpoofer
- WorkspacePage
- ContextManager
- SettingsPage
- DragPayload
- wifi_windows.py
- BaseForm
- FlowLayout
- DropZone
- paint_mark
- Draw
- filter_overlay.py
- PopupEntrance
- PauseMenu
- .__init__
- WindowBarButton
- .label
- Camera
- NoteBrowser
- VectorField
- palette_generator.py
- .build_summary
- compile_filter
- .add_setting_row
- FooterModal
- SummaryDrawer
- .collect
- Json
- ._draw_text
- ComboColumn
- ElidingLabel
- _Grip
- ToggleButton
- ModbusBuffer
- _Chip
- WindowEdges
- SmoothWheel
- SectionCard
- StripChartBase
- ap_commands.py
- .fill
- QWidget
- _Dim
- .integer
- menu_bar.py
- Report
- MenuBar
- Denier
- DockArea
- Builder
- CallbackRegistry
- PacketTreeview
- Builder
- NoteCache
- Replay
- AnimationManager
- FileStream
- WorkspaceSelectPage
- NetFilterQueue
- PopupWindow
- MaterialEditorPopup
- .refresh_usage
- _Gaps
- .__init__
- MitmTable
- .__init__
- ShiftWheel
- Page
- .__init__
- Wifi
- .strip_chart_layout
- .columnconfigure
- QuickChoice
- paint_panel
- MainWindow
- Attack
- Master
- Slave
- Visual
- .add_deadspace
- .build_description_tab
- StatusBell
- IP Forwarding
- SettingsSection
- Troubleshooting
- grab_window
- GuideBook
- .__init__
- ._scan_for_networks
- Install NMap
- Developer Setup
- NMap Scan Failed
- Wi-Fi Control Unavailable
- Index
- .save_current_page
- PageManager
- .prepare_page_config
- Toasts
- Table
- _Swallowed
- Scrim
- .authored_weights
- Can't Reach the Access Point
- Cyber-ICS Training Platform
- Host Not Found
- ARP Spoof Error
- PooledCanvasMixin
- Capture File Error
- ChoiceList
- DoS Attack Didn't Start
- .__init__
- NFQ Error
- No Network Connection
- .collapsed
- Quick Setup
- No Wi-Fi Adapter
- Sniffer Didn't Start
- ModalWindow
- json
- Wi-Fi Connection Failed
- Network Not Found
- No Saved Connection
- _DropPreview
- .__init__
- Wi-Fi Is Off
- WinDivert Couldn't Open
- .__init__
- _OnHide
- 8. Workspace
- docking.py
- important_buttons/__init__.py
- NetworkDiagramCanvas
- heading_blocks
- 1. Title Page
- PreferencesData
- FlagsForm
- NMapper
- fade_in
- .run_tool
- 2. Workspace Select Page
- 3. Window Bar
- 4. Quick Settings
- 5. Settings Page
- 6. Keybinds
- 7. Footer
- GrowingButton
- TextArea
- CheckboxOverlay
- 01_introduction.md
- 01_navigating_the_app.md
- 01_overview.md
- 01_skill_tracking.md
- 02_licensing.md
- 03_workspace_state.md
- 04_packet_kernel_tracking.md
- 05_packet_observation.md
- 06_data_replay.md
- 07_tutorial_system.md
- 08_localization_and_resolved_labels.md
- 09_packet_crafter.md
- 10_simulated_network.md
- 11_virtual_network.md
- 12_private_ap_network.md
- 13_action_record_replay.md
- 14_helper_process.md
- 15_removed_could_return.md

## God Nodes (most connected - your core abstractions)
1. `ContextManager` - 143 edges
2. `ImportantButton` - 119 edges
3. `Style` - 106 edges
4. `Overlay` - 75 edges
5. `ConfigEditor` - 62 edges
6. `BaseForm` - 62 edges
7. `Footer` - 59 edges
8. `MetaPacket` - 57 edges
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

## Communities (271 total, 179 thin omitted)

### Community 0 - "Canvas"
Cohesion: 0.07
Nodes (7): Canvas, frame_callback(), sprite(), sprite_enabled(), frame_callback(), sprite(), sprite_enabled()

### Community 2 - "VisualPalette"
Cohesion: 0.14
Nodes (4): draw_vessel(), draw_glow(), VisualPalette, DenseMesh

### Community 3 - "MetaPacket"
Cohesion: 0.08
Nodes (5): Channel, Transaction, TransactionManager, MetaPacket, Builder

### Community 7 - "_SaveLayoutAsDefault"
Cohesion: 0.16
Nodes (4): _SaveLayoutAsDefault, SaveLayoutShapeAsDefault, SaveLayoutWeightsAsDefault, message()

### Community 8 - "describe.py"
Cohesion: 0.07
Nodes (30): dhcp_type(), dns_answers(), dns_question(), endpoints(), frame_kind(), handshake_message(), info(), is_dot11_control() (+22 more)

### Community 9 - "geometry.py"
Cohesion: 0.08
Nodes (12): affine(), apply_scale_about(), get_arc_points(), get_bearing(), rotate(), scale(), translate(), padded_fit_uniform() (+4 more)

### Community 11 - "_ZoomButton"
Cohesion: 0.17
Nodes (4): ResetZoom, _ZoomButton, ZoomIn, ZoomOut

### Community 12 - "Footer"
Cohesion: 0.09
Nodes (3): Footer, local_ip(), set_text()

### Community 13 - "FilterModal"
Cohesion: 0.08
Nodes (3): FilterModal, label_key(), value_key()

### Community 14 - "Panes"
Cohesion: 0.08
Nodes (4): _SashCorners, _SashLight, _PaneContainer, Panes

### Community 15 - "Dev/Host_API.py"
Cohesion: 0.11
Nodes (16): api_data(), dashboard(), _parse_packet(), receive_data(), send_command(), set_encryption(), set_target(), status() (+8 more)

### Community 16 - "MetaStatus"
Cohesion: 0.13
Nodes (3): MetaStatus, NoticeContent, ToastCard

### Community 18 - "time"
Cohesion: 0.10
Nodes (4): DefenderMapBuffer, _is_global(), StatusBuffer, _resolve_local_mac()

### Community 20 - "background.py"
Cohesion: 0.13
Nodes (6): paint_abyss(), paint_noise_gradient(), paint_plasma(), _paint_through(), pyramid_blur(), value_noise()

### Community 23 - "SessionRecorder"
Cohesion: 0.06
Nodes (12): link_of(), action(), decode(), dumps(), header(), mark(), packet(), packet_from_meta() (+4 more)

### Community 24 - "WorkspaceSorter"
Cohesion: 0.07
Nodes (4): WorkspaceSorter, delete(), create(), rename()

### Community 26 - "SettingsSection"
Cohesion: 0.09
Nodes (7): copy(), checked_value(), is_checked(), SettingsSection, save(), save(), on_change()

### Community 27 - "DefenderStatusBuffer"
Cohesion: 0.09
Nodes (3): APCommand, DefenderStatusBuffer, _PollUnpacker

### Community 29 - "PacketColumnsModal"
Cohesion: 0.10
Nodes (7): column_category(), column_position(), is_column_available(), PacketColumnsModal, autosave(), shown_columns(), tray_columns()

### Community 31 - "FindBar"
Cohesion: 0.09
Nodes (3): FindBar, walk(), FindField

### Community 32 - "app.py"
Cohesion: 0.11
Nodes (6): App, FadeIn, covered(), settle(), uncovered(), __getattr__()

### Community 34 - "Process"
Cohesion: 0.04
Nodes (7): flush(), flush_all(), run(), NetFilterQueueBaseClass, ProcessManager, Process, RetentionPolicy

### Community 42 - "config_editor.py"
Cohesion: 0.10
Nodes (12): delete_workspace(), DeleteWorkspaceDialog, drop_unused_labels(), make_workspace(), NewWorkspaceDialog, relist_workspace(), rename_workspace(), RenameWorkspaceDialog (+4 more)

### Community 43 - "WifiForm"
Cohesion: 0.11
Nodes (4): set_enabled(), set_read_only(), set_text(), WifiForm

### Community 44 - "CornerControls"
Cohesion: 0.16
Nodes (3): CornerControls, draw_window_bar_line(), _Strip

### Community 46 - "HVACChart"
Cohesion: 0.10
Nodes (4): DefenderHVACChart, follow_theme(), HVACChart, SniffedHVACChart

### Community 47 - "QWidget"
Cohesion: 0.08
Nodes (5): _LentPlaceholder, PeekArrow, _SideStrip, _SideTitle, TabbedPane

### Community 53 - "Overlay"
Cohesion: 0.04
Nodes (12): EditModelStyle, EditStripChartStyle, RefreshAndCloseOverlay, SelectRegisterPreset, SettingsOverlayButton, Overlay, _reopen_key(), reopen_overlays() (+4 more)

### Community 54 - "frame_callback"
Cohesion: 0.15
Nodes (9): _edge_distance(), display_name(), draw_arrow(), draw_chip(), draw_label(), frame_callback(), label_size(), place() (+1 more)

### Community 55 - "VariableModal"
Cohesion: 0.08
Nodes (8): VariableModal, autosave(), reset_all(), HostModal, autosave(), autosave(), reset_all(), shown()

### Community 57 - "style.py"
Cohesion: 0.09
Nodes (14): _StyledComboItems, StyleSignals, button_radius(), gradient_points(), is_hex(), mode_info(), _old_palette(), read_gradient() (+6 more)

### Community 58 - "Wifi"
Cohesion: 0.11
Nodes (5): _list_item(), Wifi, finish(), on_notification(), on_notification()

### Community 65 - "KalmanToggleForm"
Cohesion: 0.20
Nodes (6): hvac_kalman_enabled(), kalman_enabled(), submarine_kalman_enabled(), HVACKalmanToggleForm, KalmanToggleForm, SubmarineKalmanToggleForm

### Community 67 - ".leaf"
Cohesion: 0.13
Nodes (3): add(), click(), sync()

### Community 69 - "SlidersForm"
Cohesion: 0.12
Nodes (5): push_submarine_settings(), submarine_settings_synced(), ShiftWheelSlider, SlidersForm, slider_callback()

### Community 71 - "PacketBuffer"
Cohesion: 0.08
Nodes (3): _default_gateway_ip(), NetworkGraph, PacketBuffer

### Community 80 - "ContextManager"
Cohesion: 0.07
Nodes (12): ContextManager, DefenderWorldMap, House, StripChart, WorldMap, tooltip(), Scrollable, HVACSlidersForm (+4 more)

### Community 82 - "DragPayload"
Cohesion: 0.08
Nodes (4): WorkspaceChip, BinZone, DragHandle, DragPayload

### Community 83 - "wifi_windows.py"
Cohesion: 0.12
Nodes (17): DOT11_SSID, GUID, _guid_bytes(), WLAN_ASSOCIATION_ATTRIBUTES, WLAN_AVAILABLE_NETWORK, WLAN_AVAILABLE_NETWORK_LIST, WLAN_CONNECTION_ATTRIBUTES, WLAN_CONNECTION_NOTIFICATION_DATA (+9 more)

### Community 84 - "BaseForm"
Cohesion: 0.10
Nodes (15): BaseForm, HVACFlagsForm, SubmarineFlagsForm, ModeForm, align_decimals(), format_number(), fraction_width(), APTunnelForm (+7 more)

### Community 87 - "DropZone"
Cohesion: 0.09
Nodes (4): DropZone, _Indicator, ListZone, RowZone

### Community 88 - "paint_mark"
Cohesion: 0.15
Nodes (4): bar_inset(), minimized_thickness(), paint_mark(), bar_button_height()

### Community 90 - "filter_overlay.py"
Cohesion: 0.12
Nodes (14): conjugate(), empty_state(), Field, FilterError, join_pair(), normal_value(), parse(), Parser (+6 more)

### Community 94 - "WindowBarButton"
Cohesion: 0.10
Nodes (5): SquareButtons, toggle_maximized(), WindowBarButton, WindowControls, WindowDrag

### Community 99 - "palette_generator.py"
Cohesion: 0.24
Nodes (9): _at_lightness(), borders(), contrast(), generate(), _hex(), _hls(), inset(), lightness() (+1 more)

### Community 101 - "compile_filter"
Cohesion: 0.16
Nodes (8): compile_filter(), build(), between(), side(), end(), end_matches(), nickname(), is_broadcast()

### Community 107 - ".collect"
Cohesion: 0.15
Nodes (3): read(), remove_nested(), set_nested()

### Community 112 - "_Grip"
Cohesion: 0.15
Nodes (3): _Grip, _SashGrip, _ShadowWatch

### Community 113 - "ToggleButton"
Cohesion: 0.05
Nodes (8): ToggleButton, PausePacketConsole, StreamIncomingPacketsToMcap, ToggleDebugLabels, ToggleFullscreen, ToggleLightDarkMode, ToggleNetworkGraphRingView, ToggleStripChartAutoFit

### Community 114 - "ModbusBuffer"
Cohesion: 0.06
Nodes (3): HouseBuffer, ModbusBuffer, MapBuffer

### Community 119 - "SectionCard"
Cohesion: 0.14
Nodes (3): CategoryChip, checkbox(), SectionCard

### Community 121 - "ap_commands.py"
Cohesion: 0.11
Nodes (13): ap_tunnel_key(), _hvac_send(), push_hvac_settings(), read_hvac_state(), set_ap_tunnel(), set_encryption(), set_hvac_kalman(), set_kalman() (+5 more)

### Community 122 - ".fill"
Cohesion: 0.23
Nodes (9): page_tokens(), build_nav(), go(), on_filter(), refresh(), render(), shown(), start() (+1 more)

### Community 123 - "QWidget"
Cohesion: 0.13
Nodes (4): HideEffect, Layer, PageTransition, TransitionOverlay

### Community 124 - "_Dim"
Cohesion: 0.14
Nodes (3): _Dim, _Drawer, _FollowResize

### Community 126 - "menu_bar.py"
Cohesion: 0.05
Nodes (14): ButtonGroup, offered_sections(), GoForwardToNextPage, align_labels(), ToggleBookmark, ShowHelpMessage, _FollowResize, global_buttons() (+6 more)

### Community 136 - "Replay"
Cohesion: 0.08
Nodes (3): _dialog_parent(), file_dialog(), Replay

### Community 138 - "FileStream"
Cohesion: 0.06
Nodes (3): Sniffer, FileStream, Loader

### Community 144 - "MaterialEditorPopup"
Cohesion: 0.10
Nodes (3): MaterialEditor, preview(), MaterialEditorPopup

### Community 151 - ".__init__"
Cohesion: 0.14
Nodes (6): status(), kind_color(), clicked(), sheet(), open_notice(), session_stamp()

### Community 155 - "Wifi"
Cohesion: 0.08
Nodes (7): _in_nm_context(), Wifi, finish(), on_activated(), on_state_changed(), on_timeout(), cached()

### Community 156 - ".strip_chart_layout"
Cohesion: 0.18
Nodes (6): choose_time_step(), decimals_for_step(), format_max_decimals(), format_tick(), nice_number(), nice_ticks()

### Community 158 - "QuickChoice"
Cohesion: 0.08
Nodes (4): QuickChoice, SelectBackground, SelectColorTheme, background_choices()

### Community 159 - "paint_panel"
Cohesion: 0.16
Nodes (3): blurred_shape(), paint_panel(), surface_shadow()

### Community 161 - "Attack"
Cohesion: 0.18
Nodes (3): Attack, PreAttack, toggle_IP_Forward

### Community 169 - "IP Forwarding"
Cohesion: 0.40
Nodes (4): IP Forwarding, Linux, macOS / other systems, Windows

### Community 171 - "Troubleshooting"
Cohesion: 0.20
Nodes (9): Developer setup problems, "Install NMap" error, Linux packages fail to install, No administrator prompt, or you clicked No, Saved work disappears, or a "permission denied" error appears on launch, Scans or the sniffer fail on Windows even as administrator, The app won't start, The IP forwarding check doesn't print 1 (+1 more)

### Community 172 - "grab_window"
Cohesion: 0.32
Nodes (3): copy_screenshot(), grab_window(), save_screenshot()

### Community 175 - "._scan_for_networks"
Cohesion: 0.53
Nodes (4): finish(), on_last_scan_changed(), on_scanned(), on_timeout()

### Community 176 - "Install NMap"
Cohesion: 0.50
Nodes (3): Fix, Install NMap, Still not found?

### Community 178 - "Developer Setup"
Cohesion: 0.25
Nodes (7): 1. Install the tools, 2. Clone the repository, 3. Create the virtual environment, 4. Install the requirements, 5. Run the app, Check your setup, Developer Setup

### Community 179 - "NMap Scan Failed"
Cohesion: 0.50
Nodes (3): Common causes, NMap Scan Failed, Then

### Community 180 - "Wi-Fi Control Unavailable"
Cohesion: 0.50
Nodes (3): Linux, Wi-Fi Control Unavailable, Windows

### Community 181 - "Index"
Cohesion: 0.25
Nodes (7): Footer Items, GUI Terms, Index, Quick Settings, Testbed processor roles, Window Bar buttons - left to right, Window Bar buttons - right to left

### Community 188 - "Table"
Cohesion: 0.29
Nodes (4): Table, fill_order(), key(), spread_order()

### Community 193 - ".authored_weights"
Cohesion: 0.33
Nodes (3): valid(), walk(), walk()

### Community 196 - "Cyber-ICS Training Platform"
Cohesion: 0.22
Nodes (6): graphify, Cyber-ICS Training Platform, Intended use, Prebuilt Windows exe, Repository layout, The game lives in [`game/`](game/)

### Community 209 - "Quick Setup"
Cohesion: 0.29
Nodes (6): 1. Get the app, 2. Device Setup, 3a. Linux, 3b. Windows, 4. Launch it, Quick Setup

### Community 214 - "json"
Cohesion: 0.09
Nodes (5): build_name(), main(), write_build_info(), BuildInfo, git()

### Community 227 - "8. Workspace"
Cohesion: 0.33
Nodes (5): 8. Workspace, Do, Notice, Panels, Why

### Community 228 - "docking.py"
Cohesion: 0.14
Nodes (17): add_tab(), find(), from_tree(), split(), is_split(), leaf(), leaf_of(), move_panel() (+9 more)

### Community 229 - "important_buttons/__init__.py"
Cohesion: 0.02
Nodes (44): AbortAllNetworkActions, ImportantButton, open_in_browser(), ClearAllCapturedBufferData, ClearModbusAndModelData, ClearNetworkHosts, ClearPacketConsole, ClearSavedWorkspaceInputs (+36 more)

### Community 232 - "1. Title Page"
Cohesion: 0.40
Nodes (4): 1. Title Page, Do, Notice, Why

### Community 235 - "NMapper"
Cohesion: 0.14
Nodes (3): NMapper, InterfaceManager, job()

### Community 238 - "2. Workspace Select Page"
Cohesion: 0.40
Nodes (4): 2. Workspace Select Page, Do, Notice, Why

### Community 239 - "3. Window Bar"
Cohesion: 0.40
Nodes (4): 3. Window Bar, Do, Notice, Why

### Community 240 - "4. Quick Settings"
Cohesion: 0.40
Nodes (4): 4. Quick Settings, Do, Notice, Why

### Community 241 - "5. Settings Page"
Cohesion: 0.40
Nodes (4): 5. Settings Page, Do, Notice, Why

### Community 242 - "6. Keybinds"
Cohesion: 0.40
Nodes (4): 6. Keybinds, Do, Notice, Why

### Community 244 - "7. Footer"
Cohesion: 0.40
Nodes (4): 7. Footer, Do, Notice, Why

### Community 247 - "GrowingButton"
Cohesion: 0.08
Nodes (4): TitlePage, TitleFooter, GrowingButton, TitleMenu

### Community 251 - "CheckboxOverlay"
Cohesion: 0.04
Nodes (10): developer_text(), PanelButton, CheckboxOverlay, form_order(), ChooseShownDefenderFlagForms, ChooseShownDefenderModbusForms, ChooseShownModbusTableForms, ChooseShownNetworkActionForms (+2 more)

## Knowledge Gaps
- **179 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ContextManager` connect `ContextManager` to `CallbackRegistry`, `AnimationManager`, `geometry.py`, `time`, `background.py`, `ShiftWheel`, `.start_session`, `Process`, `Style`, `LocalizationManager`, `config_editor.py`, `Preferences`, `Overlay`, `.save_current_page`, `PageManager`, `Performance`, `style.py`, `Toasts`, `KeyBinds`, `Router`, `InputManager`, `.reload_preferences`, `.discover`, `BaseForm`, `json`, `filter_overlay.py`, `docking.py`, `important_buttons/__init__.py`, `Json`, `SmoothWheel`, `CheckboxOverlay`, `menu_bar.py`?**
  _High betweenness centrality (0.234) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `ContextManager` (e.g. with `AnimationManager` and `ClickManager`) actually correct?**
  _`ContextManager` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `Canvas` be split into smaller, more focused modules?**
  _Cohesion score 0.07394957983193277 - nodes in this community are weakly interconnected._
- **Why does `Style` connect `Style` to `.start_session`, `.material`, `important_buttons/__init__.py`, `.theme_family`, `.save_theme`, `.lift_button`, `ContextManager`, `._build_stylesheet`, `._contrast`, `_DressedWidgets`, `Overlay`, `.preset_name`, `.texture_brush`, `style.py`, `SettingsSection`, `CheckboxOverlay`, `menu_bar.py`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Style` (e.g. with `ContextManager` and `SettingsSection`) actually correct?**
  _`Style` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `.card` be split into smaller, more focused modules?**
  _Cohesion score 0.09274193548387097 - nodes in this community are weakly interconnected._
- **Why does `Draw` connect `Draw` to `ContextManager`, `Canvas`, `Camera`, `._draw_text`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._