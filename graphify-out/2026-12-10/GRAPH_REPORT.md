# Graph Report - cybersecurity-game  (2026-12-06)

## Corpus Check
- 350 files · ~285,455 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 32 file(s) not represented in the graph (top: .ino 8, .pcap 5, .pcapng 4)

## Summary
- 5146 nodes · 10592 edges · 279 communities (94 shown, 185 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 520 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `994ac5d6`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- .__init__
- .card
- Proximity
- MetaPacket
- .material
- confirm_dialog
- describe.py
- math
- Report
- _ZoomButton
- Footer
- FilterModal
- Panes
- Dev/Host_API.py
- ._build_stylesheet
- .add_setting_row
- NetworkMesh
- VisualPalette
- VisualBackground
- WrapLayout
- SessionRecorder
- WorkspaceSorter
- Toast
- SettingsSection
- DefenderStatusBuffer
- .restyle
- PacketColumnsModal
- AttackHMI_relay_ramp_attack.py
- FindBar
- DropZone
- time
- GuideModal
- Draw
- Style
- ConfigEditor
- LocalizationManager
- config_editor.py
- WifiForm
- WindowControls
- WifiBaseClass
- HVACChart
- QWidget
- QWidget
- LayoutEditor
- CombinedTable
- _DressedWidgets
- Preferences
- frame_callback
- HostModal
- Performance
- style.py
- Wifi
- TabStrip
- Modify
- KeyBinds
- Router
- .__init__
- Builder
- app.py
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
- PageManager
- open_favorite_page.py
- ContextManager
- SettingsPage
- DragHandle
- wifi_windows.py
- network_action_panel/_builder.py
- FlowLayout
- ListZone
- CornerControls
- Draw
- FadeOut
- MapBuffer
- PauseMenu
- BaseForm
- WindowDrag
- bare_icon
- Camera
- NoteBrowser
- VectorField
- palette_generator.py
- .build_summary
- NativeFrame
- filter_overlay.py
- .new_tab
- FooterModal
- SummaryDrawer
- .collect
- Json
- ._draw_line
- ComboColumn
- .columnconfigure
- _Grip
- ToggleButton
- channels/__init__.py
- _Chip
- WindowEdges
- .__init__
- SelectBackground
- StripChartBase
- ap_commands.py
- .fill
- QWidget
- menu_bar.py
- .integer
- _RightZoneRoom
- _SaveLayoutAsDefault
- MenuBar
- Denier
- QRect
- Canvas
- AnimationManager
- PacketTreeview
- Builder
- NoteCache
- Replay
- panel
- Loader
- WorkspaceSelectPage
- VariableModal
- GrowingButton
- NetFilterQueue
- PopupWindow
- MaterialEditorPopup
- .build_tabs
- .__init__
- .add_deadspace
- SectionCard
- PopupEntrance
- MitmTable
- MetaStatus
- ShiftWheel
- router.py
- .build_menu_bar_section
- Wifi
- .strip_chart_layout
- .arrow
- QuickChoice
- paint_panel
- MainWindow
- Attack
- Master
- Slave
- QWidget
- Overlay
- IP Forwarding
- SettingsSection
- Troubleshooting
- grab_window
- GuideBook
- _Gaps
- ._scan_for_networks
- Install NMap
- Process
- Developer Setup
- NMap Scan Failed
- Wi-Fi Control Unavailable
- Index
- .save_current_page
- .prepare_page_config
- Toasts
- Table
- ToastCard
- Scrim
- .label
- .authored_weights
- Can't Reach the Access Point
- Cyber-ICS Training Platform
- Host Not Found
- ARP Spoof Error
- .__init__
- PooledCanvasMixin
- Capture File Error
- DoS Attack Didn't Start
- NFQ Error
- .__init__
- No Network Connection
- DockArea
- Quick Setup
- No Wi-Fi Adapter
- Sniffer Didn't Start
- ModalWindow
- threading
- Wi-Fi Connection Failed
- Network Not Found
- No Saved Connection
- .__init__
- Wi-Fi Is Off
- WinDivert Couldn't Open
- paint_mark
- ChoiceList
- 8. Workspace
- docking.py
- important_buttons/__init__.py
- style_tables
- heading_blocks
- 1. Title Page
- context_manager.py
- flags.py
- NMapper
- fade_in
- .run_tool
- 2. Workspace Select Page
- 3. Window Bar
- 4. Quick Settings
- 5. Settings Page
- 6. Keybinds
- 7. Footer
- DenseMesh
- DragPayload
- TitleMenu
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
- .build_description_tab
- .play
- HideEffect

## God Nodes (most connected - your core abstractions)
1. `ContextManager` - 143 edges
2. `ImportantButton` - 120 edges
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

## Communities (279 total, 185 thin omitted)

### Community 0 - ".__init__"
Cohesion: 0.11
Nodes (6): frame_callback(), sprite(), sprite_enabled(), frame_callback(), sprite(), sprite_enabled()

### Community 3 - "MetaPacket"
Cohesion: 0.08
Nodes (4): Channel, Transaction, TransactionManager, MetaPacket

### Community 7 - "confirm_dialog"
Cohesion: 0.05
Nodes (12): ClearSavedWorkspaceInputs, DeleteAllUserData, DeleteAllWorkspaceSavedData, column_position(), shown_columns(), tray_columns(), SavePacketColumnsAsDefault, ask_to_quit() (+4 more)

### Community 8 - "describe.py"
Cohesion: 0.07
Nodes (29): dhcp_type(), dns_answers(), dns_question(), endpoints(), frame_kind(), handshake_message(), info(), is_dot11_control() (+21 more)

### Community 9 - "math"
Cohesion: 0.12
Nodes (7): draw_vessel(), apply_scale_about(), get_arc_points(), get_bearing(), rotate(), scale(), translate()

### Community 11 - "_ZoomButton"
Cohesion: 0.17
Nodes (4): ResetZoom, _ZoomButton, ZoomIn, ZoomOut

### Community 12 - "Footer"
Cohesion: 0.09
Nodes (3): Footer, local_ip(), set_text()

### Community 13 - "FilterModal"
Cohesion: 0.10
Nodes (3): FilterModal, label_key(), value_key()

### Community 14 - "Panes"
Cohesion: 0.10
Nodes (3): _SashCorners, _SashLight, Panes

### Community 15 - "Dev/Host_API.py"
Cohesion: 0.11
Nodes (15): api_data(), dashboard(), _parse_packet(), receive_data(), send_command(), set_encryption(), set_target(), status() (+7 more)

### Community 20 - "VisualPalette"
Cohesion: 0.09
Nodes (8): paint_abyss(), paint_noise_gradient(), paint_plasma(), _paint_through(), value_noise(), draw_glow(), Visual, VisualPalette

### Community 23 - "SessionRecorder"
Cohesion: 0.06
Nodes (12): link_of(), action(), decode(), dumps(), header(), mark(), packet(), packet_from_meta() (+4 more)

### Community 24 - "WorkspaceSorter"
Cohesion: 0.10
Nodes (4): WorkspaceSorter, delete(), create(), rename()

### Community 26 - "SettingsSection"
Cohesion: 0.09
Nodes (7): copy(), checked_value(), is_checked(), SettingsSection, save(), save(), on_change()

### Community 29 - "PacketColumnsModal"
Cohesion: 0.12
Nodes (5): RowZone, column_category(), is_column_available(), PacketColumnsModal, autosave()

### Community 31 - "FindBar"
Cohesion: 0.09
Nodes (3): FindBar, walk(), FindField

### Community 34 - "time"
Cohesion: 0.06
Nodes (9): flush(), flush_all(), run(), Buffer, StatusBuffer, Notice, FileStream, RetentionPolicy (+1 more)

### Community 42 - "config_editor.py"
Cohesion: 0.09
Nodes (13): delete_workspace(), DeleteWorkspaceDialog, drop_unused_labels(), make_workspace(), NewWorkspaceDialog, relist_workspace(), rename_workspace(), RenameWorkspaceDialog (+5 more)

### Community 43 - "WifiForm"
Cohesion: 0.11
Nodes (4): set_enabled(), set_read_only(), set_text(), WifiForm

### Community 46 - "HVACChart"
Cohesion: 0.10
Nodes (4): DefenderHVACChart, follow_theme(), HVACChart, SniffedHVACChart

### Community 47 - "QWidget"
Cohesion: 0.08
Nodes (5): _LentPlaceholder, PeekArrow, _SideStrip, _SideTitle, TabbedPane

### Community 54 - "frame_callback"
Cohesion: 0.15
Nodes (9): _edge_distance(), display_name(), draw_arrow(), draw_chip(), draw_label(), frame_callback(), label_size(), place() (+1 more)

### Community 55 - "HostModal"
Cohesion: 0.15
Nodes (6): EditNetworkHosts, HostModal, autosave(), autosave(), reset_all(), shown()

### Community 57 - "style.py"
Cohesion: 0.13
Nodes (11): button_radius(), is_hex(), mode_info(), _old_palette(), read_gradient(), read_theme(), resolve_materials(), shade() (+3 more)

### Community 58 - "Wifi"
Cohesion: 0.11
Nodes (5): _list_item(), Wifi, finish(), on_notification(), on_notification()

### Community 65 - "app.py"
Cohesion: 0.11
Nodes (3): App, FadeIn, __getattr__()

### Community 69 - "SlidersForm"
Cohesion: 0.12
Nodes (5): push_submarine_settings(), submarine_settings_synced(), ShiftWheelSlider, SlidersForm, slider_callback()

### Community 71 - "PacketBuffer"
Cohesion: 0.08
Nodes (4): _default_gateway_ip(), _is_global(), NetworkGraph, PacketBuffer

### Community 75 - "DefenderModbusBuffer"
Cohesion: 0.06
Nodes (3): DefenderMapBuffer, DefenderModbusBuffer, _PollUnpacker

### Community 80 - "ContextManager"
Cohesion: 0.06
Nodes (18): ContextManager, House, NetworkDiagramCanvas, StripChart, form_order(), Scrollable, TextArea, HVACSlidersForm (+10 more)

### Community 83 - "wifi_windows.py"
Cohesion: 0.12
Nodes (17): DOT11_SSID, GUID, _guid_bytes(), WLAN_ASSOCIATION_ATTRIBUTES, WLAN_AVAILABLE_NETWORK, WLAN_AVAILABLE_NETWORK_LIST, WLAN_CONNECTION_ATTRIBUTES, WLAN_CONNECTION_NOTIFICATION_DATA (+9 more)

### Community 84 - "network_action_panel/_builder.py"
Cohesion: 0.08
Nodes (10): Sniffer, ElidingLabel, APConnectForm, APTunnelForm, ArpForm, DosForm, EncryptionForm, KalmanForm (+2 more)

### Community 92 - "PauseMenu"
Cohesion: 0.05
Nodes (5): _Dim, _Drawer, _FollowResize, _OnHide, PauseMenu

### Community 93 - "BaseForm"
Cohesion: 0.04
Nodes (5): BaseForm, ModeForm, start_encryption(), stop_encryption(), SniffForm

### Community 96 - "Camera"
Cohesion: 0.10
Nodes (6): affine(), Camera, padded_fit_uniform(), padded_fit_uniform_reverse(), zoom_and_pan(), zoom_and_pan_reverse()

### Community 99 - "palette_generator.py"
Cohesion: 0.24
Nodes (9): _at_lightness(), borders(), contrast(), generate(), _hex(), _hls(), inset(), lightness() (+1 more)

### Community 102 - "filter_overlay.py"
Cohesion: 0.12
Nodes (14): conjugate(), empty_state(), Field, FilterError, join_pair(), normal_value(), parse(), Parser (+6 more)

### Community 108 - "Json"
Cohesion: 0.08
Nodes (4): Json, _dialog_parent(), file_dialog(), Paths

### Community 112 - "_Grip"
Cohesion: 0.15
Nodes (3): _Grip, _SashGrip, _ShadowWatch

### Community 113 - "ToggleButton"
Cohesion: 0.04
Nodes (8): ToggleButton, PausePacketConsole, StreamIncomingPacketsToMcap, ToggleDebugLabels, ToggleFullscreen, ToggleLightDarkMode, ToggleNetworkGraphRingView, ToggleStripChartAutoFit

### Community 114 - "channels/__init__.py"
Cohesion: 0.08
Nodes (3): HouseBuffer, ModbusBuffer, _resolve_local_mac()

### Community 121 - "ap_commands.py"
Cohesion: 0.10
Nodes (19): ap_tunnel_enabled(), ap_tunnel_key(), encryption_enabled(), encryption_key(), hvac_kalman_enabled(), _hvac_send(), kalman_enabled(), push_hvac_settings() (+11 more)

### Community 122 - ".fill"
Cohesion: 0.23
Nodes (9): page_tokens(), build_nav(), go(), on_filter(), refresh(), render(), shown(), start() (+1 more)

### Community 123 - "QWidget"
Cohesion: 0.17
Nodes (3): Layer, PageTransition, TransitionOverlay

### Community 124 - "menu_bar.py"
Cohesion: 0.05
Nodes (17): ButtonGroup, offered_sections(), GoBackToPreviousPage, GoForwardToNextPage, RefreshCurrentPage, ToggleBookmark, RefreshAndCloseOverlay, ShowHelpMessage (+9 more)

### Community 127 - "_SaveLayoutAsDefault"
Cohesion: 0.16
Nodes (4): _SaveLayoutAsDefault, SaveLayoutShapeAsDefault, SaveLayoutWeightsAsDefault, message()

### Community 131 - "Canvas"
Cohesion: 0.14
Nodes (3): Canvas, DefenderWorldMap, WorldMap

### Community 132 - "AnimationManager"
Cohesion: 0.07
Nodes (4): AnimationManager, CallbackRegistry, ClickManager, _GlobalClickFilter

### Community 133 - "PacketTreeview"
Cohesion: 0.05
Nodes (9): compile_filter(), build(), between(), side(), end(), end_matches(), nickname(), is_broadcast() (+1 more)

### Community 136 - "Replay"
Cohesion: 0.08
Nodes (3): dissect(), RecordFilter, Replay

### Community 140 - "VariableModal"
Cohesion: 0.24
Nodes (3): VariableModal, autosave(), reset_all()

### Community 144 - "MaterialEditorPopup"
Cohesion: 0.10
Nodes (3): MaterialEditor, preview(), MaterialEditorPopup

### Community 148 - "SectionCard"
Cohesion: 0.10
Nodes (4): CategoryChip, checkbox(), SectionCard, WorkspaceChip

### Community 151 - "MetaStatus"
Cohesion: 0.10
Nodes (6): MetaStatus, kind_color(), clicked(), sheet(), open_notice(), session_stamp()

### Community 153 - "router.py"
Cohesion: 0.13
Nodes (3): WorkspacePage, NotFound, Page

### Community 155 - "Wifi"
Cohesion: 0.08
Nodes (7): _in_nm_context(), Wifi, finish(), on_activated(), on_state_changed(), on_timeout(), cached()

### Community 156 - ".strip_chart_layout"
Cohesion: 0.18
Nodes (6): choose_time_step(), decimals_for_step(), format_max_decimals(), format_tick(), nice_number(), nice_ticks()

### Community 159 - "paint_panel"
Cohesion: 0.09
Nodes (4): _Peek, blurred_shape(), paint_panel(), surface_shadow()

### Community 161 - "Attack"
Cohesion: 0.18
Nodes (3): Attack, PreAttack, toggle_IP_Forward

### Community 165 - "QWidget"
Cohesion: 0.20
Nodes (4): _reopen_key(), reopen_overlays(), _shown_triggers(), take_open_overlays()

### Community 167 - "Overlay"
Cohesion: 0.04
Nodes (11): tooltip(), align_labels(), EditModelStyle, EditStripChartStyle, EditWorkspaceAvailability, SelectRegisterPreset, SettingsOverlayButton, Overlay (+3 more)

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
Cohesion: 0.36
Nodes (4): finish(), on_last_scan_changed(), on_scanned(), on_timeout()

### Community 176 - "Install NMap"
Cohesion: 0.50
Nodes (3): Fix, Install NMap, Still not found?

### Community 177 - "Process"
Cohesion: 0.06
Nodes (3): APPoller, ProcessManager, Process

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

### Community 190 - "ToastCard"
Cohesion: 0.12
Nodes (3): NoticeContent, _Swallowed, ToastCard

### Community 193 - ".authored_weights"
Cohesion: 0.33
Nodes (3): valid(), walk(), walk()

### Community 196 - "Cyber-ICS Training Platform"
Cohesion: 0.22
Nodes (6): graphify, Cyber-ICS Training Platform, Intended use, Prebuilt Windows exe, Repository layout, The game lives in [`game/`](game/)

### Community 208 - "DockArea"
Cohesion: 0.07
Nodes (3): DockArea, visit(), drain_evenly()

### Community 209 - "Quick Setup"
Cohesion: 0.29
Nodes (6): 1. Get the app, 2. Device Setup, 3a. Linux, 3b. Windows, 4. Launch it, Quick Setup

### Community 214 - "threading"
Cohesion: 0.05
Nodes (7): build_name(), main(), write_build_info(), write_readme(), BuildInfo, git(), NetFilterQueueBaseClass

### Community 223 - "paint_mark"
Cohesion: 0.17
Nodes (3): bar_inset(), minimized_thickness(), paint_mark()

### Community 227 - "8. Workspace"
Cohesion: 0.33
Nodes (5): 8. Workspace, Do, Notice, Panels, Why

### Community 228 - "docking.py"
Cohesion: 0.14
Nodes (17): add_tab(), find(), from_tree(), split(), is_split(), leaf(), leaf_of(), move_panel() (+9 more)

### Community 229 - "important_buttons/__init__.py"
Cohesion: 0.03
Nodes (32): AbortAllNetworkActions, ImportantButton, open_in_browser(), ClearAllCapturedBufferData, ClearModbusAndModelData, ClearNetworkHosts, ClearPacketConsole, ConfigureThisWorkspace (+24 more)

### Community 232 - "1. Title Page"
Cohesion: 0.40
Nodes (4): 1. Title Page, Do, Notice, Why

### Community 234 - "flags.py"
Cohesion: 0.24
Nodes (3): FlagsForm, HVACFlagsForm, SubmarineFlagsForm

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

### Community 247 - "TitleMenu"
Cohesion: 0.12
Nodes (3): TitlePage, TitleFooter, TitleMenu

### Community 251 - "CheckboxOverlay"
Cohesion: 0.07
Nodes (7): PanelButton, CheckboxOverlay, ChooseShownDefenderFlagForms, ChooseShownDefenderModbusForms, ChooseShownModbusTableForms, ChooseShownNetworkActionForms, ChooseShownPacketConsoleColumns

### Community 273 - ".play"
Cohesion: 0.60
Nodes (3): covered(), settle(), uncovered()

## Knowledge Gaps
- **185 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ContextManager` connect `ContextManager` to `AnimationManager`, `confirm_dialog`, `.reset_page`, `.reload_preferences`, `VisualPalette`, `ShiftWheel`, `router.py`, `.start_session`, `time`, `Style`, `Overlay`, `LocalizationManager`, `config_editor.py`, `WifiForm`, `Process`, `Preferences`, `Performance`, `style.py`, `Toasts`, `KeyBinds`, `Router`, `InputManager`, `PacketBuffer`, `PageManager`, `open_favorite_page.py`, `network_action_panel/_builder.py`, `docking.py`, `important_buttons/__init__.py`, `filter_overlay.py`, `context_manager.py`, `flags.py`, `Json`, `channels/__init__.py`, `.__init__`, `ap_commands.py`, `CheckboxOverlay`, `menu_bar.py`?**
  _High betweenness centrality (0.244) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `ContextManager` (e.g. with `AnimationManager` and `ClickManager`) actually correct?**
  _`ContextManager` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `.__init__` be split into smaller, more focused modules?**
  _Cohesion score 0.10507246376811594 - nodes in this community are weakly interconnected._
- **Why does `Style` connect `Style` to `.start_session`, `.material`, `important_buttons/__init__.py`, `.theme_family`, `Overlay`, `context_manager.py`, `.save_theme`, `open_favorite_page.py`, `ContextManager`, `._build_stylesheet`, `menu_bar.py`, `_DressedWidgets`, `.__init__`, `.texture_brush`, `style.py`, `SettingsSection`, `.restyle`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Style` (e.g. with `ContextManager` and `SettingsSection`) actually correct?**
  _`Style` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `.card` be split into smaller, more focused modules?**
  _Cohesion score 0.09274193548387097 - nodes in this community are weakly interconnected._
- **Why does `Draw` connect `Draw` to `.__init__`, `Camera`, `Canvas`, `._draw_line`, `ContextManager`, `.circle`, `.arrow`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._