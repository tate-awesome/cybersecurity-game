# Graph Report - cybersecurity-game  (2026-12-10)

## Corpus Check
- 350 files · ~285,745 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 32 file(s) not represented in the graph (top: .ino 8, .pcap 5, .pcapng 4)

## Summary
- 5151 nodes · 10310 edges · 303 communities (92 shown, 211 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 519 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ab145fe4`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- .__init__
- .card
- Process
- MetaPacket
- quit_application.py
- describe.py
- geometry.py
- Report
- _ZoomButton
- Footer
- FilterModal
- Panes
- ap_commands.py
- ._build_stylesheet
- .fill_base
- NetworkMesh
- Proximity
- VisualBackground
- FlowLayout
- SessionRecorder
- WorkspaceSorter
- Toast
- SettingsSection
- DefenderStatusBuffer
- PacketColumnsModal
- AttackHMI_relay_ramp_attack.py
- FindBar
- Style
- Buffer
- GuideModal
- Draw
- ButtonModal
- .click_open
- _DrawerLayout
- LocalizationManager
- .save_theme
- config_editor.py
- WifiForm
- compile_filter
- WifiBaseClass
- HVACChart
- QWidget
- paint_panel
- LayoutEditor
- CombinedTable
- _DressedWidgets
- Preferences
- Page
- HostModal
- Performance
- themes.py
- wifi_windows.py
- Modify
- KeyBinds
- Router
- Builder
- App
- .restyle
- ConfigEditor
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
- OpenFavoritePage
- ContextManager
- SettingsPage
- DragHandle
- QWidget
- ElidingLabel
- MainWindow
- VisualPalette
- ShiftWheel
- record_schema.py
- Draw
- FadeIn
- MapBuffer
- PauseMenu
- WindowDrag
- Camera
- NoteBrowser
- VectorField
- palette_generator.py
- .build_summary
- MaterialEditorPopup
- packet_filter.py
- QWidget
- .render_blurred
- FooterModal
- SummaryDrawer
- NativeFrame
- Json
- ._draw_text
- ComboColumn
- .columnconfigure
- _Grip
- ToggleButton
- buffer_manager.py
- CornerControls
- WindowEdges
- .__init__
- Scanlines
- StripChartBase
- KalmanToggleForm
- .fill
- QWidget
- _Dim
- .integer
- FileStream
- _SaveLayoutAsDefault
- MenuBar
- Denier
- QRect
- Canvas
- ClickManager
- PacketTreeview
- Builder
- NoteCache
- Replay
- Loader
- VariableModal
- StripChartLayout
- NetFilterQueue
- PopupWindow
- MaterialEditor
- version.py
- Builder
- .add_deadspace
- SectionCard
- PopupEntrance
- MitmTable
- kind_color
- AnimationManager
- APPoller
- CallbackRegistry
- Wifi
- time_core/transforms.py
- tray_columns
- QuickChoice
- widgets/__init__.py
- .changed
- arp_poisoner.py
- Master
- Slave
- menu_bar.py
- ToggleLightDarkMode
- Overlay
- NetFilterQueue
- IP Forwarding
- SettingsSection
- Troubleshooting
- screenshot.py
- ToggleBookmark
- WindowControls
- MetaStatus
- Install NMap
- Sniffer
- Developer Setup
- NMap Scan Failed
- Wi-Fi Control Unavailable
- Index
- .save_current_page
- .prepare_page_config
- Toasts
- _RightZoneRoom
- ToastCard
- Scrim
- .label
- .authored_weights
- StatusBell
- Can't Reach the Access Point
- Cyber-ICS Training Platform
- Host Not Found
- ARP Spoof Error
- .__init__
- PooledCanvasMixin
- Capture File Error
- APConnectForm
- DoS Attack Didn't Start
- NFQ Error
- blurred_shape
- No Network Connection
- DockArea
- Quick Setup
- No Wi-Fi Adapter
- Sniffer Didn't Start
- ModalWindow
- sys
- Wi-Fi Connection Failed
- Network Not Found
- No Saved Connection
- .__init__
- .__init__
- Wi-Fi Is Off
- WinDivert Couldn't Open
- ChoiceList
- 8. Workspace
- walk
- important_buttons/__init__.py
- style_tables
- InterfaceManager
- 1. Title Page
- pyside6_qtcore
- FlagsForm
- NMapper
- .select
- .run_tool
- 2. Workspace Select Page
- 3. Window Bar
- 4. Quick Settings
- 5. Settings Page
- 6. Keybinds
- 7. Footer
- offered_sections
- .__init__
- GrowingButton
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
- SelectBackground
- EditWorkspaceAvailability
- .play
- HideEffect
- StreamIncomingPacketsToMcap
- ToggleDebugLabels
- ModeForm
- ToggleFullscreen
- ToggleNetworkGraphRingView
- Visualizer.py
- from_tree
- to_tree
- .button
- DenseMesh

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

## Communities (303 total, 211 thin omitted)

### Community 0 - ".__init__"
Cohesion: 0.33
Nodes (3): frame_callback(), sprite(), sprite_enabled()

### Community 2 - "Process"
Cohesion: 0.04
Nodes (5): flush(), flush_all(), run(), NetFilterQueueBaseClass, Process

### Community 3 - "MetaPacket"
Cohesion: 0.07
Nodes (4): Channel, Transaction, TransactionManager, MetaPacket

### Community 8 - "describe.py"
Cohesion: 0.07
Nodes (30): dhcp_type(), dns_answers(), dns_question(), endpoints(), frame_kind(), handshake_message(), info(), is_dot11_control() (+22 more)

### Community 9 - "geometry.py"
Cohesion: 0.10
Nodes (9): affine(), apply_scale_about(), get_arc_points(), get_bearing(), rotate(), scale(), translate(), padded_fit_uniform() (+1 more)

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

### Community 15 - "ap_commands.py"
Cohesion: 0.07
Nodes (33): api_data(), dashboard(), _parse_packet(), receive_data(), send_command(), set_encryption(), set_target(), status() (+25 more)

### Community 18 - ".fill_base"
Cohesion: 0.21
Nodes (5): paint_abyss(), paint_noise_gradient(), paint_plasma(), _paint_through(), value_noise()

### Community 22 - "FlowLayout"
Cohesion: 0.05
Nodes (4): FlowLayout, WrapLayout, _Gaps, Builder

### Community 23 - "SessionRecorder"
Cohesion: 0.09
Nodes (3): RecordFilter, RetentionPolicy, SessionRecorder

### Community 24 - "WorkspaceSorter"
Cohesion: 0.06
Nodes (6): WorkspaceSorter, delete(), create(), rename(), DragPayload, DropZone

### Community 26 - "SettingsSection"
Cohesion: 0.10
Nodes (5): checked_value(), is_checked(), SettingsSection, save(), save()

### Community 27 - "DefenderStatusBuffer"
Cohesion: 0.09
Nodes (3): APCommand, DefenderStatusBuffer, _PollUnpacker

### Community 29 - "PacketColumnsModal"
Cohesion: 0.15
Nodes (5): RowZone, column_category(), is_column_available(), PacketColumnsModal, autosave()

### Community 31 - "FindBar"
Cohesion: 0.09
Nodes (3): FindBar, walk(), FindField

### Community 34 - "Buffer"
Cohesion: 0.07
Nodes (4): Buffer, StatusBuffer, Notice, read()

### Community 35 - "GuideModal"
Cohesion: 0.07
Nodes (5): OpenGuideIntro, Chapter, GuideBook, GuideModal, heading_blocks()

### Community 37 - "ButtonModal"
Cohesion: 0.16
Nodes (4): EditModelStyle, EditStripChartStyle, SettingsOverlayButton, ButtonModal

### Community 42 - "config_editor.py"
Cohesion: 0.07
Nodes (16): walk(), delete_workspace(), DeleteWorkspaceDialog, drop_unused_labels(), make_workspace(), NewWorkspaceDialog, relist_workspace(), remove_nested() (+8 more)

### Community 43 - "WifiForm"
Cohesion: 0.11
Nodes (4): set_enabled(), set_read_only(), set_text(), WifiForm

### Community 44 - "compile_filter"
Cohesion: 0.14
Nodes (9): compile_filter(), build(), between(), side(), end(), end_matches(), nickname(), is_broadcast() (+1 more)

### Community 46 - "HVACChart"
Cohesion: 0.08
Nodes (4): DefenderHVACChart, follow_theme(), HVACChart, SniffedHVACChart

### Community 47 - "QWidget"
Cohesion: 0.06
Nodes (6): _LentPlaceholder, PeekArrow, _SideStrip, _SideTitle, TabbedPane, TabStrip

### Community 48 - "paint_panel"
Cohesion: 0.10
Nodes (4): bar_inset(), paint_mark(), _Peek, paint_panel()

### Community 50 - "CombinedTable"
Cohesion: 0.05
Nodes (15): _edge_distance(), display_name(), draw_arrow(), draw_chip(), draw_label(), frame_callback(), label_size(), place() (+7 more)

### Community 54 - "Page"
Cohesion: 0.13
Nodes (3): WorkspaceSelectPage, NotFound, Page

### Community 55 - "HostModal"
Cohesion: 0.16
Nodes (5): HostModal, autosave(), autosave(), reset_all(), shown()

### Community 57 - "themes.py"
Cohesion: 0.13
Nodes (10): button_radius(), is_hex(), mode_info(), _old_palette(), read_gradient(), read_theme(), resolve_materials(), shade() (+2 more)

### Community 58 - "wifi_windows.py"
Cohesion: 0.06
Nodes (22): DOT11_SSID, GUID, _guid_bytes(), _list_item(), Wifi, finish(), on_notification(), on_notification() (+14 more)

### Community 67 - "ConfigEditor"
Cohesion: 0.04
Nodes (7): ConfigEditor, read_note(), refresh_preview(), add(), click(), sync(), in_layout()

### Community 69 - "SlidersForm"
Cohesion: 0.14
Nodes (3): ShiftWheelSlider, SlidersForm, slider_callback()

### Community 71 - "PacketBuffer"
Cohesion: 0.08
Nodes (3): _default_gateway_ip(), NetworkGraph, PacketBuffer

### Community 72 - "CycleBox"
Cohesion: 0.11
Nodes (4): empty_state(), to_state(), CycleBox, CycleOption

### Community 80 - "ContextManager"
Cohesion: 0.08
Nodes (18): ContextManager, shorten_line(), zoom_and_pan(), DefenderWorldMap, House, WorldMap, BaseForm, align_decimals() (+10 more)

### Community 82 - "DragHandle"
Cohesion: 0.07
Nodes (4): BinZone, DragHandle, _Indicator, ListZone

### Community 88 - "record_schema.py"
Cohesion: 0.16
Nodes (10): link_of(), action(), decode(), dumps(), header(), mark(), packet(), packet_from_meta() (+2 more)

### Community 90 - "FadeIn"
Cohesion: 0.14
Nodes (3): DesktopFade, FadeIn, FadeOut

### Community 99 - "palette_generator.py"
Cohesion: 0.24
Nodes (9): _at_lightness(), borders(), contrast(), generate(), _hex(), _hls(), inset(), lightness() (+1 more)

### Community 102 - "packet_filter.py"
Cohesion: 0.13
Nodes (11): conjugate(), Field, FilterError, join_pair(), normal_value(), parse(), Parser, quote() (+3 more)

### Community 103 - "QWidget"
Cohesion: 0.10
Nodes (4): is_switch(), Rows, SettingCell, TopLayout

### Community 112 - "_Grip"
Cohesion: 0.15
Nodes (3): _Grip, _SashGrip, _ShadowWatch

### Community 114 - "buffer_manager.py"
Cohesion: 0.06
Nodes (5): DefenderMapBuffer, HouseBuffer, ModbusBuffer, _is_global(), _resolve_local_mac()

### Community 122 - ".fill"
Cohesion: 0.23
Nodes (9): page_tokens(), build_nav(), go(), on_filter(), refresh(), render(), shown(), start() (+1 more)

### Community 123 - "QWidget"
Cohesion: 0.17
Nodes (3): Layer, PageTransition, TransitionOverlay

### Community 124 - "_Dim"
Cohesion: 0.11
Nodes (4): _Dim, _Drawer, _FollowResize, _OnHide

### Community 126 - "FileStream"
Cohesion: 0.10
Nodes (3): _dialog_parent(), file_dialog(), FileStream

### Community 127 - "_SaveLayoutAsDefault"
Cohesion: 0.16
Nodes (4): _SaveLayoutAsDefault, SaveLayoutShapeAsDefault, SaveLayoutWeightsAsDefault, message()

### Community 128 - "MenuBar"
Cohesion: 0.04
Nodes (5): bare_icon(), _FollowResize, global_buttons(), icon_button(), MenuBar

### Community 130 - "QRect"
Cohesion: 0.08
Nodes (3): _Chip, _DropPreview, DropTarget

### Community 140 - "VariableModal"
Cohesion: 0.24
Nodes (3): VariableModal, autosave(), reset_all()

### Community 148 - "SectionCard"
Cohesion: 0.11
Nodes (4): CategoryChip, checkbox(), SectionCard, WorkspaceChip

### Community 151 - "kind_color"
Cohesion: 0.12
Nodes (6): status(), kind_color(), clicked(), sheet(), open_notice(), session_stamp()

### Community 155 - "Wifi"
Cohesion: 0.05
Nodes (12): _in_nm_context(), Wifi, finish(), on_activated(), on_state_changed(), on_timeout(), cached(), finish() (+4 more)

### Community 156 - "time_core/transforms.py"
Cohesion: 0.17
Nodes (6): choose_time_step(), decimals_for_step(), format_max_decimals(), format_tick(), nice_number(), nice_ticks()

### Community 157 - "tray_columns"
Cohesion: 0.25
Nodes (3): column_position(), shown_columns(), tray_columns()

### Community 159 - "widgets/__init__.py"
Cohesion: 0.04
Nodes (19): NetworkDiagramCanvas, StripChart, form_order(), EditModbusRegisterDisplay, PausePacketConsole, SelectRegisterPreset, ToggleStripChartAutoFit, Scrollable (+11 more)

### Community 161 - "arp_poisoner.py"
Cohesion: 0.15
Nodes (3): Attack, PreAttack, toggle_IP_Forward

### Community 165 - "menu_bar.py"
Cohesion: 0.08
Nodes (12): WorkspacePage, minimized_thickness(), align_labels(), reopen_overlays(), take_open_overlays(), bar_button_height(), toggle_maximized(), window_bar_button_height() (+4 more)

### Community 169 - "IP Forwarding"
Cohesion: 0.40
Nodes (4): IP Forwarding, Linux, macOS / other systems, Windows

### Community 171 - "Troubleshooting"
Cohesion: 0.20
Nodes (9): Developer setup problems, "Install NMap" error, Linux packages fail to install, No administrator prompt, or you clicked No, Saved work disappears, or a "permission denied" error appears on launch, Scans or the sniffer fail on Windows even as administrator, The app won't start, The IP forwarding check doesn't print 1 (+1 more)

### Community 172 - "screenshot.py"
Cohesion: 0.33
Nodes (3): copy_screenshot(), grab_window(), save_screenshot()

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

### Community 190 - "ToastCard"
Cohesion: 0.14
Nodes (3): NoticeContent, _Swallowed, ToastCard

### Community 193 - ".authored_weights"
Cohesion: 0.33
Nodes (3): valid(), walk(), walk()

### Community 196 - "Cyber-ICS Training Platform"
Cohesion: 0.22
Nodes (6): graphify, Cyber-ICS Training Platform, Intended use, Prebuilt Windows exe, Repository layout, The game lives in [`game/`](game/)

### Community 208 - "DockArea"
Cohesion: 0.08
Nodes (3): DockArea, visit(), drain_evenly()

### Community 209 - "Quick Setup"
Cohesion: 0.29
Nodes (6): 1. Get the app, 2. Device Setup, 3a. Linux, 3b. Windows, 4. Launch it, Quick Setup

### Community 214 - "sys"
Cohesion: 0.24
Nodes (4): build_name(), main(), write_build_info(), write_readme()

### Community 219 - ".__init__"
Cohesion: 0.33
Nodes (3): frame_callback(), sprite(), sprite_enabled()

### Community 227 - "8. Workspace"
Cohesion: 0.33
Nodes (5): 8. Workspace, Do, Notice, Panels, Why

### Community 228 - "walk"
Cohesion: 0.13
Nodes (12): add_tab(), find(), is_split(), leaf_of(), move_panel(), new_id(), normalize(), tidy() (+4 more)

### Community 229 - "important_buttons/__init__.py"
Cohesion: 0.02
Nodes (42): AbortAllNetworkActions, ImportantButton, open_in_browser(), ClearAllCapturedBufferData, ClearModbusAndModelData, ClearNetworkHosts, ClearPacketConsole, ClearSavedWorkspaceInputs (+34 more)

### Community 232 - "1. Title Page"
Cohesion: 0.40
Nodes (4): 1. Title Page, Do, Notice, Why

### Community 233 - "pyside6_qtcore"
Cohesion: 0.05
Nodes (7): Paths, PreferencesData, gradient_points(), tooltip(), draw_glow(), Visual, background_choices()

### Community 234 - "FlagsForm"
Cohesion: 0.24
Nodes (3): FlagsForm, HVACFlagsForm, SubmarineFlagsForm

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
Cohesion: 0.10
Nodes (7): PanelButton, CheckboxOverlay, ChooseShownDefenderFlagForms, ChooseShownDefenderModbusForms, ChooseShownModbusTableForms, ChooseShownNetworkActionForms, ChooseShownPacketConsoleColumns

### Community 273 - ".play"
Cohesion: 0.60
Nodes (3): covered(), settle(), uncovered()

### Community 289 - "from_tree"
Cohesion: 0.50
Nodes (3): from_tree(), split(), leaf()

## Knowledge Gaps
- **108 isolated node(s):** `DOT11_SSID`, `WLAN_INTERFACE_INFO`, `WLAN_INTERFACE_INFO_LIST`, `WLAN_AVAILABLE_NETWORK`, `WLAN_AVAILABLE_NETWORK_LIST` (+103 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2191 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **211 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ContextManager` connect `ContextManager` to `Process`, `ClickManager`, `quit_application.py`, `.reload_preferences`, `AnimationManager`, `Wifi`, `.start_session`, `widgets/__init__.py`, `Style`, `menu_bar.py`, `LocalizationManager`, `config_editor.py`, `screenshot.py`, `Preferences`, `Performance`, `Toasts`, `KeyBinds`, `Router`, `InputManager`, `PageManager`, `ShiftWheel`, `important_buttons/__init__.py`, `pyside6_qtcore`, `Json`, `buffer_manager.py`, `.__init__`, `CheckboxOverlay`?**
  _High betweenness centrality (0.241) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `ContextManager` (e.g. with `AnimationManager` and `ClickManager`) actually correct?**
  _`ContextManager` has 16 INFERRED edges - model-reasoned connections that need verification._
- **What connects `DOT11_SSID`, `WLAN_INTERFACE_INFO`, `WLAN_INTERFACE_INFO_LIST` to the rest of the system?**
  _108 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `.card` be split into smaller, more focused modules?**
  _Cohesion score 0.09274193548387097 - nodes in this community are weakly interconnected._
- **Why does `Style` connect `Style` to `.restyle`, `.material`, `important_buttons/__init__.py`, `.theme_family`, `menu_bar.py`, `Overlay`, `pyside6_qtcore`, `.save_theme`, `ContextManager`, `._build_stylesheet`, `_DressedWidgets`, `.__init__`, `.texture_brush`, `SettingsSection`, `.start_session`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Style` (e.g. with `ContextManager` and `SettingsSection`) actually correct?**
  _`Style` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `Process` be split into smaller, more focused modules?**
  _Cohesion score 0.04159495123350545 - nodes in this community are weakly interconnected._