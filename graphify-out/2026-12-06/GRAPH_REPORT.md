# Graph Report - cybersecurity-game  (2026-12-06)

## Corpus Check
- 350 files · ~285,278 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 32 file(s) not represented in the graph (top: .ino 8, .pcap 5, .pcapng 4)

## Summary
- 5139 nodes · 10582 edges · 279 communities (104 shown, 175 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 520 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `994ac5d6`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- .__init__
- .card
- Visual
- MetaPacket
- confirm_dialog
- describe.py
- geometry.py
- menu_bar.py
- Footer
- FilterModal
- Panes
- Dev/Host_API.py
- ._build_stylesheet
- StatusBuffer
- NetworkMesh
- VisualPalette
- VisualBackground
- WrapLayout
- SessionRecorder
- WorkspaceSorter
- Toast
- SettingsSection
- DefenderStatusBuffer
- filter_overlay.py
- PacketColumnsModal
- AttackHMI_relay_ramp_attack.py
- FindBar
- DropZone
- Process
- GuideModal
- Draw
- Style
- ConfigEditor
- _Peek
- LocalizationManager
- config_editor.py
- WifiForm
- WindowBarButton
- WifiBaseClass
- HVACChart
- QWidget
- WorkspaceSaveResetButton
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
- Panel
- ButtonModal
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
- .__init__
- ContextManager
- SettingsPage
- DragHandle
- wifi_windows.py
- BaseForm
- FlowLayout
- _Indicator
- window_chrome.py
- Draw
- FadeIn
- MapBuffer
- PauseMenu
- .__init__
- WindowDrag
- PeekArrow
- Camera
- NoteBrowser
- VectorField
- palette_generator.py
- .build_summary
- compile_filter
- FilterError
- QWidget
- FooterModal
- SummaryDrawer
- .collect
- Json
- ._draw_text
- ComboColumn
- .fixed_width_wrapper
- _Grip
- ToggleButton
- channels/__init__.py
- _Chip
- WindowEdges
- SmoothWheel
- SectionCard
- StripChartBase
- ap_commands.py
- .fill
- QWidget
- pause_menu.py
- .integer
- .__init__
- save_layout_as_default.py
- MenuBar
- Denier
- DockArea
- Canvas
- AnimationManager
- PacketTreeview
- Builder
- NoteCache
- Replay
- Page
- APPoller
- WorkspaceSelectPage
- VariableModal
- GrowingButton
- NetFilterQueue
- PopupWindow
- MaterialEditorPopup
- .build_tabs
- NewWorkspaceDialog
- Scrollable
- WorkspaceChip
- PopupEntrance
- MitmTable
- MetaStatus
- ShiftWheel
- Prod/Host_API.py
- Wifi
- .strip_chart_layout
- core/transforms.py
- QuickChoice
- paint_panel
- MainWindow
- Attack
- Master
- Slave
- FileStream
- QWidget
- Scanlines
- Overlay
- StatusBell
- IP Forwarding
- SettingsSection
- Troubleshooting
- grab_window
- GuideBook
- modbus_panel/_builder.py
- ._scan_for_networks
- Install NMap
- ProcessManager
- Developer Setup
- NMap Scan Failed
- Wi-Fi Control Unavailable
- Index
- .save_current_page
- PageManager
- .prepare_page_config
- Toasts
- Table
- ToggleBookmark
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
- ChoiceList
- DoS Attack Didn't Start
- NFQ Error
- _PollUnpacker
- No Network Connection
- .collapsed
- Quick Setup
- No Wi-Fi Adapter
- Sniffer Didn't Start
- ModalWindow
- os
- Wi-Fi Connection Failed
- .connect_to_saved_wifi
- Network Not Found
- No Saved Connection
- _DropPreview
- .__init__
- Wi-Fi Is Off
- WinDivert Couldn't Open
- paint_mark
- .restyle
- 8. Workspace
- docking.py
- important_buttons/__init__.py
- style_tables
- heading_blocks
- 1. Title Page
- PreferencesData
- FlagsForm
- Report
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
- ModeForm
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

## Communities (279 total, 175 thin omitted)

### Community 0 - ".__init__"
Cohesion: 0.11
Nodes (6): frame_callback(), sprite(), sprite_enabled(), frame_callback(), sprite(), sprite_enabled()

### Community 3 - "MetaPacket"
Cohesion: 0.07
Nodes (5): Channel, Transaction, TransactionManager, MetaPacket, Builder

### Community 7 - "confirm_dialog"
Cohesion: 0.06
Nodes (8): DeleteAllUserData, DeleteAllWorkspaceSavedData, SavePacketColumnsAsDefault, ask_to_quit(), QuitApplication, RefreshCurrentPage, ResetCurrentPageToDefaults, confirm_dialog()

### Community 8 - "describe.py"
Cohesion: 0.07
Nodes (29): dhcp_type(), dns_answers(), dns_question(), endpoints(), frame_kind(), handshake_message(), info(), is_dot11_control() (+21 more)

### Community 9 - "geometry.py"
Cohesion: 0.13
Nodes (6): apply_scale_about(), get_arc_points(), get_bearing(), rotate(), scale(), translate()

### Community 11 - "menu_bar.py"
Cohesion: 0.10
Nodes (6): AbortAllNetworkActions, GoForwardToNextPage, ResetZoom, _ZoomButton, ZoomIn, ZoomOut

### Community 12 - "Footer"
Cohesion: 0.09
Nodes (3): Footer, local_ip(), set_text()

### Community 13 - "FilterModal"
Cohesion: 0.09
Nodes (3): FilterModal, label_key(), value_key()

### Community 14 - "Panes"
Cohesion: 0.11
Nodes (3): _SashCorners, _SashLight, Panes

### Community 15 - "Dev/Host_API.py"
Cohesion: 0.22
Nodes (8): api_data(), dashboard(), _parse_packet(), receive_data(), send_command(), set_encryption(), set_target(), status()

### Community 20 - "VisualPalette"
Cohesion: 0.12
Nodes (8): draw_vessel(), paint_abyss(), paint_noise_gradient(), paint_plasma(), _paint_through(), value_noise(), draw_glow(), VisualPalette

### Community 23 - "SessionRecorder"
Cohesion: 0.06
Nodes (12): link_of(), action(), decode(), dumps(), header(), mark(), packet(), packet_from_meta() (+4 more)

### Community 24 - "WorkspaceSorter"
Cohesion: 0.10
Nodes (4): WorkspaceSorter, delete(), create(), rename()

### Community 26 - "SettingsSection"
Cohesion: 0.10
Nodes (6): checked_value(), is_checked(), SettingsSection, save(), save(), on_change()

### Community 28 - "filter_overlay.py"
Cohesion: 0.14
Nodes (10): _is_global(), conjugate(), empty_state(), Field, join_pair(), normal_value(), quote(), to_state() (+2 more)

### Community 29 - "PacketColumnsModal"
Cohesion: 0.10
Nodes (7): ChooseShownPacketConsoleColumns, column_category(), column_position(), is_column_available(), PacketColumnsModal, autosave(), tray_columns()

### Community 31 - "FindBar"
Cohesion: 0.09
Nodes (3): FindBar, walk(), FindField

### Community 34 - "Process"
Cohesion: 0.05
Nodes (6): Buffer, Notice, Sniffer, Process, RetentionPolicy, read()

### Community 42 - "config_editor.py"
Cohesion: 0.14
Nodes (10): delete_workspace(), drop_unused_labels(), make_workspace(), relist_workspace(), rename_workspace(), workspace_folder(), workspace_labels(), workspace_name_problems() (+2 more)

### Community 43 - "WifiForm"
Cohesion: 0.11
Nodes (4): set_enabled(), set_read_only(), set_text(), WifiForm

### Community 44 - "WindowBarButton"
Cohesion: 0.19
Nodes (3): bar_button_height(), WindowBarButton, WindowControls

### Community 46 - "HVACChart"
Cohesion: 0.10
Nodes (4): DefenderHVACChart, follow_theme(), HVACChart, SniffedHVACChart

### Community 54 - "frame_callback"
Cohesion: 0.15
Nodes (9): _edge_distance(), display_name(), draw_arrow(), draw_chip(), draw_label(), frame_callback(), label_size(), place() (+1 more)

### Community 55 - "HostModal"
Cohesion: 0.16
Nodes (5): HostModal, autosave(), autosave(), reset_all(), shown()

### Community 57 - "style.py"
Cohesion: 0.09
Nodes (14): _StyledComboItems, StyleSignals, button_radius(), gradient_points(), is_hex(), mode_info(), _old_palette(), read_gradient() (+6 more)

### Community 58 - "Wifi"
Cohesion: 0.11
Nodes (6): _list_item(), Wifi, finish(), on_notification(), on_notification(), WLAN_CONNECTION_PARAMETERS

### Community 63 - "Panel"
Cohesion: 0.04
Nodes (9): NetworkDiagramCanvas, StripChart, TextArea, Builder, Builder, Builder, _DrawerLayout, Panel (+1 more)

### Community 67 - ".leaf"
Cohesion: 0.13
Nodes (3): add(), click(), sync()

### Community 69 - "SlidersForm"
Cohesion: 0.12
Nodes (5): push_submarine_settings(), submarine_settings_synced(), ShiftWheelSlider, SlidersForm, slider_callback()

### Community 71 - "PacketBuffer"
Cohesion: 0.07
Nodes (4): DefenderMapBuffer, _default_gateway_ip(), NetworkGraph, PacketBuffer

### Community 79 - ".__init__"
Cohesion: 0.05
Nodes (4): ConnectToHomeNetwork, LinkToPage, OpenFavoritePage, ToggleDebugLabels

### Community 80 - "ContextManager"
Cohesion: 0.10
Nodes (4): ContextManager, RowZone, shown_columns(), MarkdownModal

### Community 83 - "wifi_windows.py"
Cohesion: 0.12
Nodes (16): DOT11_SSID, GUID, _guid_bytes(), WLAN_ASSOCIATION_ATTRIBUTES, WLAN_AVAILABLE_NETWORK, WLAN_AVAILABLE_NETWORK_LIST, WLAN_CONNECTION_ATTRIBUTES, WLAN_CONNECTION_NOTIFICATION_DATA (+8 more)

### Community 84 - "BaseForm"
Cohesion: 0.07
Nodes (14): BaseForm, HVACFlagsForm, SubmarineFlagsForm, HVACKalmanToggleForm, KalmanToggleForm, SubmarineKalmanToggleForm, APTunnelForm, ArpForm (+6 more)

### Community 88 - "window_chrome.py"
Cohesion: 0.13
Nodes (6): CornerControls, draw_window_bar_line(), _Strip, window_bar_button_height(), window_bar_height(), window_bar_room()

### Community 90 - "FadeIn"
Cohesion: 0.14
Nodes (3): DesktopFade, FadeIn, FadeOut

### Community 93 - ".__init__"
Cohesion: 0.07
Nodes (3): APConnectForm, start_encryption(), stop_encryption()

### Community 94 - "WindowDrag"
Cohesion: 0.14
Nodes (3): SquareButtons, toggle_maximized(), WindowDrag

### Community 95 - "PeekArrow"
Cohesion: 0.13
Nodes (3): PeekArrow, bare_icon(), icon_button()

### Community 99 - "palette_generator.py"
Cohesion: 0.24
Nodes (9): _at_lightness(), borders(), contrast(), generate(), _hex(), _hls(), inset(), lightness() (+1 more)

### Community 101 - "compile_filter"
Cohesion: 0.14
Nodes (9): compile_filter(), build(), between(), side(), end(), end_matches(), nickname(), is_broadcast() (+1 more)

### Community 102 - "FilterError"
Cohesion: 0.23
Nodes (5): FilterError, parse(), Parser, split_outside_quotes(), tokenize()

### Community 103 - "QWidget"
Cohesion: 0.11
Nodes (3): is_switch(), SettingCell, TopLayout

### Community 112 - "_Grip"
Cohesion: 0.15
Nodes (3): _Grip, _SashGrip, _ShadowWatch

### Community 113 - "ToggleButton"
Cohesion: 0.05
Nodes (7): ToggleButton, PausePacketConsole, StreamIncomingPacketsToMcap, ToggleFullscreen, ToggleLightDarkMode, ToggleNetworkGraphRingView, ToggleStripChartAutoFit

### Community 114 - "channels/__init__.py"
Cohesion: 0.06
Nodes (4): HouseBuffer, ModbusBuffer, _resolve_local_mac(), NetFilterQueueBaseClass

### Community 121 - "ap_commands.py"
Cohesion: 0.15
Nodes (16): ap_tunnel_enabled(), ap_tunnel_key(), encryption_enabled(), encryption_key(), hvac_kalman_enabled(), _hvac_send(), kalman_enabled(), push_hvac_settings() (+8 more)

### Community 122 - ".fill"
Cohesion: 0.23
Nodes (9): page_tokens(), build_nav(), go(), on_filter(), refresh(), render(), shown(), start() (+1 more)

### Community 123 - "QWidget"
Cohesion: 0.17
Nodes (3): Layer, PageTransition, TransitionOverlay

### Community 124 - "pause_menu.py"
Cohesion: 0.07
Nodes (7): GoBackToPreviousPage, OpenPauseMenu, ShowHelpMessage, _Dim, _Drawer, _FollowResize, _OnHide

### Community 126 - ".__init__"
Cohesion: 0.11
Nodes (3): _FollowResize, global_buttons(), _RightZoneRoom

### Community 127 - "save_layout_as_default.py"
Cohesion: 0.17
Nodes (4): _SaveLayoutAsDefault, SaveLayoutShapeAsDefault, SaveLayoutWeightsAsDefault, message()

### Community 131 - "Canvas"
Cohesion: 0.09
Nodes (6): Canvas, DefenderWorldMap, House, WorldMap, Builder, is_on()

### Community 132 - "AnimationManager"
Cohesion: 0.08
Nodes (4): AnimationManager, CallbackRegistry, ClickManager, _GlobalClickFilter

### Community 136 - "Replay"
Cohesion: 0.08
Nodes (3): dissect(), RecordFilter, Replay

### Community 137 - "Page"
Cohesion: 0.14
Nodes (4): WorkspacePage, NotFound, Page, panel()

### Community 140 - "VariableModal"
Cohesion: 0.24
Nodes (3): VariableModal, autosave(), reset_all()

### Community 144 - "MaterialEditorPopup"
Cohesion: 0.10
Nodes (3): MaterialEditor, preview(), MaterialEditorPopup

### Community 146 - "NewWorkspaceDialog"
Cohesion: 0.15
Nodes (3): DeleteWorkspaceDialog, NewWorkspaceDialog, RenameWorkspaceDialog

### Community 147 - "Scrollable"
Cohesion: 0.06
Nodes (6): _Gaps, Scrollable, Builder, Builder, Builder, Builder

### Community 148 - "WorkspaceChip"
Cohesion: 0.16
Nodes (3): CategoryChip, checkbox(), WorkspaceChip

### Community 151 - "MetaStatus"
Cohesion: 0.13
Nodes (4): MetaStatus, kind_color(), sheet(), session_stamp()

### Community 154 - "Prod/Host_API.py"
Cohesion: 0.21
Nodes (7): api_data(), dashboard(), _parse_packet(), receive_data(), send_command(), set_encryption(), status()

### Community 155 - "Wifi"
Cohesion: 0.11
Nodes (3): _in_nm_context(), Wifi, cached()

### Community 156 - ".strip_chart_layout"
Cohesion: 0.18
Nodes (6): choose_time_step(), decimals_for_step(), format_max_decimals(), format_tick(), nice_number(), nice_ticks()

### Community 157 - "core/transforms.py"
Cohesion: 0.19
Nodes (6): affine(), padded_fit_uniform(), padded_fit_uniform_reverse(), shorten_line(), zoom_and_pan(), zoom_and_pan_reverse()

### Community 158 - "QuickChoice"
Cohesion: 0.06
Nodes (8): ButtonGroup, offered_sections(), align_labels(), QuickChoice, SelectBackground, SelectColorTheme, Section, background_choices()

### Community 159 - "paint_panel"
Cohesion: 0.12
Nodes (4): _SideStrip, blurred_shape(), paint_panel(), surface_shadow()

### Community 161 - "Attack"
Cohesion: 0.18
Nodes (3): Attack, PreAttack, toggle_IP_Forward

### Community 164 - "FileStream"
Cohesion: 0.12
Nodes (3): _dialog_parent(), file_dialog(), FileStream

### Community 165 - "QWidget"
Cohesion: 0.19
Nodes (4): _reopen_key(), reopen_overlays(), _shown_triggers(), take_open_overlays()

### Community 167 - "Overlay"
Cohesion: 0.09
Nodes (6): EditStripChartStyle, EditWorkspaceAvailability, RefreshAndCloseOverlay, SelectRegisterPreset, SettingsOverlayButton, Overlay

### Community 169 - "IP Forwarding"
Cohesion: 0.40
Nodes (4): IP Forwarding, Linux, macOS / other systems, Windows

### Community 171 - "Troubleshooting"
Cohesion: 0.20
Nodes (9): Developer setup problems, "Install NMap" error, Linux packages fail to install, No administrator prompt, or you clicked No, Saved work disappears, or a "permission denied" error appears on launch, Scans or the sniffer fail on Windows even as administrator, The app won't start, The IP forwarding check doesn't print 1 (+1 more)

### Community 172 - "grab_window"
Cohesion: 0.32
Nodes (3): copy_screenshot(), grab_window(), save_screenshot()

### Community 174 - "modbus_panel/_builder.py"
Cohesion: 0.31
Nodes (3): align_decimals(), format_number(), fraction_width()

### Community 175 - "._scan_for_networks"
Cohesion: 0.36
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

### Community 190 - "ToastCard"
Cohesion: 0.14
Nodes (3): NoticeContent, _Swallowed, ToastCard

### Community 193 - ".authored_weights"
Cohesion: 0.33
Nodes (3): valid(), walk(), walk()

### Community 196 - "Cyber-ICS Training Platform"
Cohesion: 0.22
Nodes (6): graphify, Cyber-ICS Training Platform, Intended use, Prebuilt Windows exe, Repository layout, The game lives in [`game/`](game/)

### Community 209 - "Quick Setup"
Cohesion: 0.29
Nodes (6): 1. Get the app, 2. Device Setup, 3a. Linux, 3b. Windows, 4. Launch it, Quick Setup

### Community 214 - "os"
Cohesion: 0.05
Nodes (9): build_name(), main(), write_build_info(), write_readme(), flush(), flush_all(), run(), BuildInfo (+1 more)

### Community 216 - ".connect_to_saved_wifi"
Cohesion: 0.23
Nodes (4): finish(), on_activated(), on_state_changed(), on_timeout()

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
Cohesion: 0.04
Nodes (28): ImportantButton, open_in_browser(), ClearAllCapturedBufferData, ClearModbusAndModelData, ClearNetworkHosts, ClearPacketConsole, ConfigureThisWorkspace, CopyScreenshot (+20 more)

### Community 232 - "1. Title Page"
Cohesion: 0.40
Nodes (4): 1. Title Page, Do, Notice, Why

### Community 235 - "Report"
Cohesion: 0.08
Nodes (7): Report, NMapper, InterfaceManager, job(), _escape(), clicked(), open_notice()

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
Cohesion: 0.15
Nodes (3): TitlePage, TitleFooter, TitleMenu

### Community 251 - "CheckboxOverlay"
Cohesion: 0.08
Nodes (10): ListZone, PanelButton, CheckboxOverlay, form_order(), ChooseShownDefenderFlagForms, ChooseShownDefenderModbusForms, ChooseShownModbusTableForms, ChooseShownNetworkActionForms (+2 more)

### Community 273 - ".play"
Cohesion: 0.60
Nodes (3): covered(), settle(), uncovered()

## Knowledge Gaps
- **175 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ContextManager` connect `ContextManager` to `Canvas`, `AnimationManager`, `confirm_dialog`, `menu_bar.py`, `VisualPalette`, `ShiftWheel`, `filter_overlay.py`, `QuickChoice`, `.start_session`, `Process`, `Style`, `Overlay`, `LocalizationManager`, `config_editor.py`, `modbus_panel/_builder.py`, `WorkspaceSaveResetButton`, `ProcessManager`, `Preferences`, `PageManager`, `Performance`, `style.py`, `Toasts`, `KeyBinds`, `Router`, `Panel`, `InputManager`, `.discover`, `.__init__`, `BaseForm`, `window_chrome.py`, `docking.py`, `important_buttons/__init__.py`, `Json`, `channels/__init__.py`, `SmoothWheel`, `CheckboxOverlay`, `pause_menu.py`, `save_layout_as_default.py`?**
  _High betweenness centrality (0.245) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `ContextManager` (e.g. with `AnimationManager` and `ClickManager`) actually correct?**
  _`ContextManager` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `.__init__` be split into smaller, more focused modules?**
  _Cohesion score 0.10507246376811594 - nodes in this community are weakly interconnected._
- **Why does `Style` connect `Style` to `.start_session`, `.restyle`, `.material`, `important_buttons/__init__.py`, `.theme_family`, `Overlay`, `.save_theme`, `.lift_button`, `menu_bar.py`, `.__init__`, `ContextManager`, `._build_stylesheet`, `_DressedWidgets`, `.texture_brush`, `style.py`, `SettingsSection`?**
  _High betweenness centrality (0.083) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Style` (e.g. with `ContextManager` and `SettingsSection`) actually correct?**
  _`Style` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `.card` be split into smaller, more focused modules?**
  _Cohesion score 0.09274193548387097 - nodes in this community are weakly interconnected._
- **Why does `Draw` connect `Draw` to `.__init__`, `Camera`, `Canvas`, `._draw_text`, `ContextManager`, `.circle`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._