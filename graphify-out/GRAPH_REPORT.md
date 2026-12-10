# Graph Report - cybersecurity-game  (2026-12-10)

## Corpus Check
- 350 files · ~285,599 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 32 file(s) not represented in the graph (top: .ino 8, .pcap 5, .pcapng 4)

## Summary
- 5149 nodes · 10307 edges · 280 communities (94 shown, 186 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 519 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `f06c6894`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- .__init__
- .card
- buffer_manager.py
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
- ap_commands.py
- ._build_stylesheet
- .fill_base
- NetworkMesh
- Visual
- VisualBackground
- WrapLayout
- SessionRecorder
- WorkspaceSorter
- Toast
- SettingsSection
- DefenderStatusBuffer
- .apply_theme
- PacketColumnsModal
- AttackHMI_relay_ramp_attack.py
- FindBar
- DragPayload
- Style
- Buffer
- GuideModal
- Draw
- ConfigEditor
- _DrawerLayout
- LocalizationManager
- .save_theme
- config_editor.py
- WifiForm
- filter_overlay.py
- WifiBaseClass
- HVACChart
- QWidget
- leaf_of
- LayoutEditor
- CombinedTable
- _DressedWidgets
- Preferences
- Packet
- frame_callback
- HostModal
- Performance
- themes.py
- wifi_windows.py
- TabStrip
- Modify
- KeyBinds
- Router
- Builder
- App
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
- link_info
- ElidingLabel
- FlowLayout
- VisualPalette
- _Indicator
- record_schema.py
- Draw
- FadeIn
- MapBuffer
- PauseMenu
- BaseForm
- WindowControls
- NewWorkspaceDialog
- Camera
- NoteBrowser
- VectorField
- palette_generator.py
- .build_summary
- MaterialEditorPopup
- FilterError
- QWidget
- FooterModal
- SummaryDrawer
- .collect
- Json
- ._draw_text
- ComboColumn
- .columnconfigure
- _Grip
- ToggleButton
- ModbusBuffer
- _Chip
- MainWindow
- ShiftWheel
- Scanlines
- StripChartBase
- KalmanToggleForm
- .fill
- QWidget
- pause_menu.py
- .slider
- FileStream
- _SaveLayoutAsDefault
- menu_bar.py
- Denier
- QRect
- Canvas
- ClickManager
- PacketTreeview
- Builder
- NoteCache
- Replay
- Loader
- WorkspaceSelectPage
- VariableModal
- StripChartLayout
- NetFilterQueue
- PopupWindow
- MaterialEditor
- .build_tabs
- Builder
- .add_deadspace
- WorkspaceChip
- .show_window
- MitmTable
- kind_color
- AnimationManager
- APPoller
- CallbackRegistry
- Wifi
- time_core/transforms.py
- QuickChoice
- widgets/__init__.py
- file_dialog
- Attack
- Master
- Slave
- toasts.py
- ToggleLightDarkMode
- Overlay
- NetFilterQueue
- IP Forwarding
- SettingsSection
- Troubleshooting
- screenshot.py
- _Swallowed
- _Gaps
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
- MetaStatus
- Scrim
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
- Builder
- No Network Connection
- DockArea
- Quick Setup
- endpoints
- No Wi-Fi Adapter
- Sniffer Didn't Start
- ModalWindow
- hardware/nmap.py
- Wi-Fi Connection Failed
- Network Not Found
- No Saved Connection
- .__init__
- .__init__
- Wi-Fi Is Off
- WinDivert Couldn't Open
- save_layout_as_default.py
- ChoiceList
- 8. Workspace
- docking.py
- important_buttons/__init__.py
- style_tables
- InterfaceManager
- 1. Title Page
- style.py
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
- .__init__
- GrowingButton
- SavePacketColumnsAsDefault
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
- shorten_line
- zoom_and_pan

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

## Communities (280 total, 186 thin omitted)

### Community 0 - ".__init__"
Cohesion: 0.33
Nodes (3): frame_callback(), sprite(), sprite_enabled()

### Community 2 - "buffer_manager.py"
Cohesion: 0.06
Nodes (3): StatusBuffer, _resolve_local_mac(), NetFilterQueueBaseClass

### Community 3 - "MetaPacket"
Cohesion: 0.07
Nodes (4): Channel, Transaction, TransactionManager, MetaPacket

### Community 7 - "confirm_dialog"
Cohesion: 0.06
Nodes (10): ClearSavedWorkspaceInputs, DeleteAllUserData, DeleteAllWorkspaceSavedData, ask_to_quit(), QuitApplication, RefreshCurrentPage, ResetCurrentPageToDefaults, ResetSavedWorkspaceLayout (+2 more)

### Community 8 - "describe.py"
Cohesion: 0.13
Nodes (6): modbus_function(), modbus_info(), modbus_summary(), name(), register_values(), tags()

### Community 9 - "math"
Cohesion: 0.09
Nodes (11): draw_vessel(), gradient_points(), affine(), apply_scale_about(), get_arc_points(), get_bearing(), rotate(), scale() (+3 more)

### Community 11 - "_ZoomButton"
Cohesion: 0.17
Nodes (4): ResetZoom, _ZoomButton, ZoomIn, ZoomOut

### Community 13 - "FilterModal"
Cohesion: 0.08
Nodes (3): FilterModal, label_key(), value_key()

### Community 14 - "Panes"
Cohesion: 0.10
Nodes (3): _SashCorners, _SashLight, Panes

### Community 15 - "ap_commands.py"
Cohesion: 0.07
Nodes (33): api_data(), dashboard(), _parse_packet(), receive_data(), send_command(), set_encryption(), set_target(), status() (+25 more)

### Community 18 - ".fill_base"
Cohesion: 0.13
Nodes (5): paint_abyss(), paint_noise_gradient(), paint_plasma(), _paint_through(), value_noise()

### Community 20 - "Visual"
Cohesion: 0.08
Nodes (3): Visual, DenseMesh, Proximity

### Community 24 - "WorkspaceSorter"
Cohesion: 0.09
Nodes (6): SectionCard, WorkspaceSorter, delete(), create(), rename(), ListZone

### Community 26 - "SettingsSection"
Cohesion: 0.08
Nodes (7): copy(), checked_value(), is_checked(), SettingsSection, save(), save(), on_change()

### Community 27 - "DefenderStatusBuffer"
Cohesion: 0.07
Nodes (4): DefenderMapBuffer, APCommand, DefenderStatusBuffer, _PollUnpacker

### Community 29 - "PacketColumnsModal"
Cohesion: 0.09
Nodes (8): RowZone, column_category(), column_position(), is_column_available(), PacketColumnsModal, autosave(), shown_columns(), tray_columns()

### Community 31 - "FindBar"
Cohesion: 0.09
Nodes (3): FindBar, walk(), FindField

### Community 32 - "DragPayload"
Cohesion: 0.08
Nodes (3): BinZone, DragPayload, DropZone

### Community 34 - "Buffer"
Cohesion: 0.08
Nodes (7): flush(), flush_all(), run(), Buffer, Notice, RetentionPolicy, read()

### Community 35 - "GuideModal"
Cohesion: 0.07
Nodes (4): Chapter, GuideBook, GuideModal, heading_blocks()

### Community 42 - "config_editor.py"
Cohesion: 0.09
Nodes (12): delete_workspace(), drop_unused_labels(), make_workspace(), relist_workspace(), rename_workspace(), workspace_folder(), workspace_labels(), workspace_name_problems() (+4 more)

### Community 43 - "WifiForm"
Cohesion: 0.11
Nodes (4): set_enabled(), set_read_only(), set_text(), WifiForm

### Community 44 - "filter_overlay.py"
Cohesion: 0.18
Nodes (8): conjugate(), empty_state(), join_pair(), quote(), split_pair(), to_state(), unquote(), tooltip()

### Community 46 - "HVACChart"
Cohesion: 0.08
Nodes (4): DefenderHVACChart, follow_theme(), HVACChart, SniffedHVACChart

### Community 47 - "QWidget"
Cohesion: 0.07
Nodes (6): _LentPlaceholder, paint_mark(), PeekArrow, _SideStrip, _SideTitle, TabbedPane

### Community 53 - "Packet"
Cohesion: 0.23
Nodes (12): dhcp_type(), dns_answers(), dns_question(), frame_kind(), info(), payload_length(), ports(), service() (+4 more)

### Community 54 - "frame_callback"
Cohesion: 0.15
Nodes (9): _edge_distance(), display_name(), draw_arrow(), draw_chip(), draw_label(), frame_callback(), label_size(), place() (+1 more)

### Community 55 - "HostModal"
Cohesion: 0.15
Nodes (5): HostModal, autosave(), autosave(), reset_all(), shown()

### Community 57 - "themes.py"
Cohesion: 0.11
Nodes (9): button_radius(), is_hex(), _old_palette(), read_gradient(), read_theme(), resolve_materials(), shade(), style_setting() (+1 more)

### Community 58 - "wifi_windows.py"
Cohesion: 0.06
Nodes (22): DOT11_SSID, GUID, _guid_bytes(), _list_item(), Wifi, finish(), on_notification(), on_notification() (+14 more)

### Community 67 - ".leaf"
Cohesion: 0.13
Nodes (3): add(), click(), sync()

### Community 69 - "SlidersForm"
Cohesion: 0.14
Nodes (3): ShiftWheelSlider, SlidersForm, slider_callback()

### Community 71 - "PacketBuffer"
Cohesion: 0.07
Nodes (4): _default_gateway_ip(), _is_global(), NetworkGraph, PacketBuffer

### Community 80 - "ContextManager"
Cohesion: 0.09
Nodes (6): ContextManager, DefenderWorldMap, House, align_decimals(), format_number(), fraction_width()

### Community 83 - "link_info"
Cohesion: 0.16
Nodes (9): handshake_message(), is_dot11_control(), is_filler(), is_lldp(), link_info(), link_summary(), meaningful_layer(), protocol() (+1 more)

### Community 88 - "record_schema.py"
Cohesion: 0.16
Nodes (10): link_of(), action(), decode(), dumps(), header(), mark(), packet(), packet_from_meta() (+2 more)

### Community 90 - "FadeIn"
Cohesion: 0.14
Nodes (3): DesktopFade, FadeIn, FadeOut

### Community 93 - "BaseForm"
Cohesion: 0.04
Nodes (10): BaseForm, ModeForm, APTunnelForm, ArpForm, DosForm, EncryptionForm, KalmanForm, NFQForm (+2 more)

### Community 94 - "WindowControls"
Cohesion: 0.07
Nodes (6): CornerControls, SquareButtons, _Strip, toggle_maximized(), WindowControls, WindowDrag

### Community 95 - "NewWorkspaceDialog"
Cohesion: 0.15
Nodes (3): DeleteWorkspaceDialog, NewWorkspaceDialog, RenameWorkspaceDialog

### Community 99 - "palette_generator.py"
Cohesion: 0.24
Nodes (9): _at_lightness(), borders(), contrast(), generate(), _hex(), _hls(), inset(), lightness() (+1 more)

### Community 102 - "FilterError"
Cohesion: 0.18
Nodes (7): Field, FilterError, normal_value(), parse(), Parser, split_outside_quotes(), tokenize()

### Community 103 - "QWidget"
Cohesion: 0.11
Nodes (3): is_switch(), SettingCell, TopLayout

### Community 112 - "_Grip"
Cohesion: 0.15
Nodes (3): _Grip, _SashGrip, _ShadowWatch

### Community 113 - "ToggleButton"
Cohesion: 0.05
Nodes (7): ToggleButton, PausePacketConsole, StreamIncomingPacketsToMcap, ToggleDebugLabels, ToggleFullscreen, ToggleNetworkGraphRingView, ToggleStripChartAutoFit

### Community 116 - "MainWindow"
Cohesion: 0.07
Nodes (3): MainWindow, NativeFrame, WindowEdges

### Community 121 - "KalmanToggleForm"
Cohesion: 0.23
Nodes (3): HVACKalmanToggleForm, KalmanToggleForm, SubmarineKalmanToggleForm

### Community 122 - ".fill"
Cohesion: 0.23
Nodes (9): page_tokens(), build_nav(), go(), on_filter(), refresh(), render(), shown(), start() (+1 more)

### Community 123 - "QWidget"
Cohesion: 0.17
Nodes (3): Layer, PageTransition, TransitionOverlay

### Community 124 - "pause_menu.py"
Cohesion: 0.08
Nodes (6): OpenPauseMenu, ToggleBookmark, _Dim, _Drawer, _FollowResize, _OnHide

### Community 128 - "menu_bar.py"
Cohesion: 0.04
Nodes (13): ShowHelpMessage, bare_icon(), _FollowResize, global_buttons(), icon_button(), MenuBar, _RightZoneRoom, bar_button_height() (+5 more)

### Community 133 - "PacketTreeview"
Cohesion: 0.05
Nodes (9): compile_filter(), build(), between(), side(), end(), end_matches(), nickname(), is_broadcast() (+1 more)

### Community 140 - "VariableModal"
Cohesion: 0.20
Nodes (3): VariableModal, autosave(), reset_all()

### Community 148 - "WorkspaceChip"
Cohesion: 0.16
Nodes (3): CategoryChip, checkbox(), WorkspaceChip

### Community 151 - "kind_color"
Cohesion: 0.13
Nodes (5): status(), kind_color(), clicked(), sheet(), session_stamp()

### Community 155 - "Wifi"
Cohesion: 0.07
Nodes (11): _in_nm_context(), Wifi, finish(), on_activated(), on_state_changed(), on_timeout(), cached(), finish() (+3 more)

### Community 156 - "time_core/transforms.py"
Cohesion: 0.17
Nodes (6): choose_time_step(), decimals_for_step(), format_max_decimals(), format_tick(), nice_number(), nice_ticks()

### Community 158 - "QuickChoice"
Cohesion: 0.06
Nodes (8): ButtonGroup, offered_sections(), align_labels(), QuickChoice, SelectBackground, SelectColorTheme, Section, background_choices()

### Community 159 - "widgets/__init__.py"
Cohesion: 0.05
Nodes (20): NetworkDiagramCanvas, StripChart, bar_inset(), minimized_thickness(), form_order(), Scrollable, TextArea, panel() (+12 more)

### Community 161 - "Attack"
Cohesion: 0.18
Nodes (3): Attack, PreAttack, toggle_IP_Forward

### Community 165 - "toasts.py"
Cohesion: 0.10
Nodes (8): PopupEntrance, NotFound, _reopen_key(), reopen_overlays(), _shown_triggers(), take_open_overlays(), open_notice(), MarkdownModal

### Community 167 - "Overlay"
Cohesion: 0.04
Nodes (8): EditModelStyle, EditStripChartStyle, EditWorkspaceAvailability, RefreshAndCloseOverlay, SelectRegisterPreset, SettingsOverlayButton, Overlay, ButtonModal

### Community 169 - "IP Forwarding"
Cohesion: 0.40
Nodes (4): IP Forwarding, Linux, macOS / other systems, Windows

### Community 171 - "Troubleshooting"
Cohesion: 0.20
Nodes (9): Developer setup problems, "Install NMap" error, Linux packages fail to install, No administrator prompt, or you clicked No, Saved work disappears, or a "permission denied" error appears on launch, Scans or the sniffer fail on Windows even as administrator, The app won't start, The IP forwarding check doesn't print 1 (+1 more)

### Community 172 - "screenshot.py"
Cohesion: 0.29
Nodes (3): copy_screenshot(), grab_window(), save_screenshot()

### Community 176 - "Install NMap"
Cohesion: 0.50
Nodes (3): Fix, Install NMap, Still not found?

### Community 177 - "Process"
Cohesion: 0.06
Nodes (3): Sniffer, ProcessManager, Process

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

### Community 190 - "MetaStatus"
Cohesion: 0.16
Nodes (3): MetaStatus, NoticeContent, ToastCard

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

### Community 210 - "endpoints"
Cohesion: 0.29
Nodes (3): endpoints(), dissect(), hardware_addresses()

### Community 214 - "hardware/nmap.py"
Cohesion: 0.07
Nodes (7): build_name(), main(), write_build_info(), write_readme(), BuildInfo, git(), local_ip()

### Community 219 - ".__init__"
Cohesion: 0.33
Nodes (3): frame_callback(), sprite(), sprite_enabled()

### Community 227 - "8. Workspace"
Cohesion: 0.33
Nodes (5): 8. Workspace, Do, Notice, Panels, Why

### Community 228 - "docking.py"
Cohesion: 0.14
Nodes (16): add_tab(), find(), from_tree(), split(), is_split(), leaf(), move_panel(), new_id() (+8 more)

### Community 229 - "important_buttons/__init__.py"
Cohesion: 0.03
Nodes (34): AbortAllNetworkActions, developer_text(), ImportantButton, open_in_browser(), ClearAllCapturedBufferData, ClearModbusAndModelData, ClearNetworkHosts, ClearPacketConsole (+26 more)

### Community 232 - "1. Title Page"
Cohesion: 0.40
Nodes (4): 1. Title Page, Do, Notice, Why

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
Cohesion: 0.09
Nodes (3): TitleFooter, GrowingButton, TitleMenu

### Community 251 - "CheckboxOverlay"
Cohesion: 0.09
Nodes (7): PanelButton, CheckboxOverlay, ChooseShownDefenderFlagForms, ChooseShownDefenderModbusForms, ChooseShownModbusTableForms, ChooseShownNetworkActionForms, ChooseShownPacketConsoleColumns

### Community 273 - ".play"
Cohesion: 0.60
Nodes (3): covered(), settle(), uncovered()

## Knowledge Gaps
- **108 isolated node(s):** `DOT11_SSID`, `WLAN_INTERFACE_INFO`, `WLAN_INTERFACE_INFO_LIST`, `WLAN_AVAILABLE_NETWORK`, `WLAN_AVAILABLE_NETWORK_LIST` (+103 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2190 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **186 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ContextManager` connect `ContextManager` to `menu_bar.py`, `buffer_manager.py`, `ClickManager`, `confirm_dialog`, `.reset_page`, `.reload_preferences`, `AnimationManager`, `QuickChoice`, `widgets/__init__.py`, `Style`, `Buffer`, `toasts.py`, `Overlay`, `LocalizationManager`, `config_editor.py`, `filter_overlay.py`, `screenshot.py`, `Process`, `Preferences`, `Performance`, `Toasts`, `KeyBinds`, `Router`, `InputManager`, `PacketBuffer`, `PageManager`, `open_favorite_page.py`, `save_layout_as_default.py`, `docking.py`, `important_buttons/__init__.py`, `style.py`, `Json`, `ShiftWheel`, `CheckboxOverlay`, `pause_menu.py`?**
  _High betweenness centrality (0.246) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `ContextManager` (e.g. with `AnimationManager` and `ClickManager`) actually correct?**
  _`ContextManager` has 16 INFERRED edges - model-reasoned connections that need verification._
- **What connects `DOT11_SSID`, `WLAN_INTERFACE_INFO`, `WLAN_INTERFACE_INFO_LIST` to the rest of the system?**
  _108 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `.card` be split into smaller, more focused modules?**
  _Cohesion score 0.10317460317460317 - nodes in this community are weakly interconnected._
- **Why does `Style` connect `Style` to `menu_bar.py`, `.material`, `.lift_button`, `.theme_family`, `important_buttons/__init__.py`, `Overlay`, `style.py`, `.save_theme`, `toasts.py`, `open_favorite_page.py`, `ContextManager`, `._build_stylesheet`, `_DressedWidgets`, `ShiftWheel`, `.setting`, `themes.py`, `SettingsSection`, `.apply_theme`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Style` (e.g. with `ContextManager` and `SettingsSection`) actually correct?**
  _`Style` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `buffer_manager.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06265664160401002 - nodes in this community are weakly interconnected._