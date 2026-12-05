# Graph Report - cybersecurity-game  (2026-12-04)

## Corpus Check
- 317 files · ~275,623 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 32 file(s) not represented in the graph (top: .ino 8, .pcap 5, .pcapng 4)

## Summary
- 4942 nodes · 10332 edges · 250 communities (89 shown, 161 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 514 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ebfd27f0`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- .__init__
- .label
- VisualPalette
- MetaPacket
- .__init__
- save_layout_as_default.py
- describe.py
- math
- .__init__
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
- NewWorkspaceDialog
- SessionRecorder
- WorkspaceSorter
- Toast
- SettingsSection
- DefenderStatusBuffer
- .new_tab
- PacketColumnsModal
- AttackHMI_relay_ramp_attack.py
- FindBar
- App
- Style
- Process
- background.py
- Draw
- .restyle
- ConfigEditor
- DockArea
- LocalizationManager
- config_editor.py
- WifiForm
- menu_bar.py
- WifiBaseClass
- HVACChart
- QWidget
- MetaStatus
- LayoutEditor
- CombinedTable
- _DressedWidgets
- Preferences
- Overlay
- frame_callback
- HostModal
- Performance
- style.py
- Wifi
- TabStrip
- Modify
- KeyBinds
- Router
- MapBuffer
- FadeIn
- DropZone
- Rows
- .leaf
- Meter
- SlidersForm
- InputManager
- channels/__init__.py
- CycleBox
- Camera
- DefenderModbusBuffer
- Constellation
- ArpSpoofer
- ContextManager
- SettingsPage
- DragHandle
- wifi_windows.py
- BaseForm
- FlowLayout
- _Indicator
- confirm_dialog
- Draw
- filter_overlay.py
- _base_button.py
- PauseMenu
- .__init__
- WindowBarButton
- widgets/__init__.py
- Camera
- NoteBrowser
- VectorField
- palette_generator.py
- WorkspaceButton
- compile_filter
- WindowEdges
- .add_setting_row
- FooterModal
- SummaryDrawer
- .collect
- Json
- ._draw_line
- ComboColumn
- ElidingLabel
- _Grip
- ToggleButton
- ModbusBuffer
- _ZoomButton
- GrowingButton
- SmoothWheel
- SectionCard
- StripChartBase
- ap_commands.py
- .fill
- QWidget
- _Dim
- SettingsSection
- window_chrome.py
- Report
- MenuBar
- Denier
- QRect
- Canvas
- DragPayload
- PacketTreeview
- Builder
- submarine_mode
- Replay
- context_manager.py
- APPoller
- WorkspaceSelectPage
- RecordFilter
- NetFilterQueue
- PopupWindow
- MaterialEditorPopup
- .build_tabs
- VariableModal
- Loader
- ProcessManager
- MitmTable
- .__init__
- ShiftWheel
- .__init__
- .__init__
- Wifi
- .strip_chart_layout
- PopupEntrance
- select_background.py
- paint_panel
- MainWindow
- Attack
- Master
- Slave
- Proximity
- .record
- Scanlines
- StatusBell
- IP Forwarding
- .integer
- file_dialog
- time
- combined.py
- ._scan_for_networks
- Install NMap
- .build_description_tab
- NMap Scan Failed
- Wi-Fi Control Unavailable
- record_schema.py
- .save_current_page
- PageManager
- .prepare_page_config
- Toasts
- ButtonModal
- BuildInfo
- .__init__
- .build_menu_bar_section
- .authored_weights
- edit_workspace_availability.py
- Can't Reach the Access Point
- Cyber-ICS Training Platform
- Host Not Found
- ARP Spoof Error
- PooledCanvasMixin
- Capture File Error
- ChoiceList
- DoS Attack Didn't Start
- NFQ Error
- No Network Connection
- walk
- Table
- No Wi-Fi Adapter
- Sniffer Didn't Start
- ModalWindow
- os
- Wi-Fi Connection Failed
- Sniffer
- Network Not Found
- No Saved Connection
- .__init__
- Wi-Fi Is Off
- WinDivert Couldn't Open
- _OnHide
- toasts.py
- .arrow
- docking.py
- important_buttons/__init__.py
- configure_this_workspace.py
- LinkToPage
- FlagsForm
- NMapper
- fade_in
- .run_tool
- .button
- HideEffect
- SelectRegisterPreset
- TitleMenu
- CheckboxOverlay

## God Nodes (most connected - your core abstractions)
1. `ContextManager` - 141 edges
2. `ImportantButton` - 119 edges
3. `Style` - 106 edges
4. `Overlay` - 83 edges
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

## Communities (250 total, 161 thin omitted)

### Community 0 - ".__init__"
Cohesion: 0.11
Nodes (6): frame_callback(), sprite(), sprite_enabled(), frame_callback(), sprite(), sprite_enabled()

### Community 2 - "VisualPalette"
Cohesion: 0.11
Nodes (4): draw_glow(), Visual, VisualPalette, DenseMesh

### Community 3 - "MetaPacket"
Cohesion: 0.07
Nodes (4): Channel, Transaction, TransactionManager, MetaPacket

### Community 4 - ".__init__"
Cohesion: 0.11
Nodes (3): _FollowResize, global_buttons(), _RightZoneRoom

### Community 7 - "save_layout_as_default.py"
Cohesion: 0.11
Nodes (5): _SaveLayoutAsDefault, SaveLayoutShapeAsDefault, SaveLayoutWeightsAsDefault, ShowHelpMessage, message()

### Community 8 - "describe.py"
Cohesion: 0.07
Nodes (30): dhcp_type(), dns_answers(), dns_question(), endpoints(), frame_kind(), handshake_message(), info(), is_dot11_control() (+22 more)

### Community 9 - "math"
Cohesion: 0.09
Nodes (9): draw_vessel(), apply_scale_about(), get_arc_points(), get_bearing(), rotate(), scale(), translate(), nice_number() (+1 more)

### Community 11 - ".__init__"
Cohesion: 0.06
Nodes (4): developer_text(), ConnectToHomeNetwork, OpenFavoritePage, icon_button()

### Community 12 - "Footer"
Cohesion: 0.08
Nodes (3): Footer, local_ip(), set_text()

### Community 13 - "FilterModal"
Cohesion: 0.08
Nodes (3): FilterModal, label_key(), value_key()

### Community 14 - "Panes"
Cohesion: 0.10
Nodes (3): _SashCorners, _SashLight, Panes

### Community 15 - "Dev/Host_API.py"
Cohesion: 0.11
Nodes (16): api_data(), dashboard(), _parse_packet(), receive_data(), send_command(), set_encryption(), set_target(), status() (+8 more)

### Community 16 - "ToastCard"
Cohesion: 0.14
Nodes (3): NoticeContent, _Swallowed, ToastCard

### Community 22 - "NewWorkspaceDialog"
Cohesion: 0.13
Nodes (3): DeleteWorkspaceDialog, NewWorkspaceDialog, RenameWorkspaceDialog

### Community 24 - "WorkspaceSorter"
Cohesion: 0.10
Nodes (4): WorkspaceSorter, delete(), create(), rename()

### Community 26 - "SettingsSection"
Cohesion: 0.11
Nodes (5): checked_value(), SettingsSection, save(), save(), on_change()

### Community 27 - "DefenderStatusBuffer"
Cohesion: 0.07
Nodes (4): DefenderMapBuffer, APCommand, DefenderStatusBuffer, _PollUnpacker

### Community 29 - "PacketColumnsModal"
Cohesion: 0.09
Nodes (9): RowZone, ChooseShownPacketConsoleColumns, column_category(), column_position(), is_column_available(), PacketColumnsModal, autosave(), shown_columns() (+1 more)

### Community 31 - "FindBar"
Cohesion: 0.09
Nodes (3): FindBar, walk(), FindField

### Community 32 - "App"
Cohesion: 0.12
Nodes (5): App, covered(), settle(), uncovered(), __getattr__()

### Community 34 - "Process"
Cohesion: 0.06
Nodes (6): Buffer, _resolve_local_mac(), NetFilterQueueBaseClass, Process, FileStream, RetentionPolicy

### Community 35 - "background.py"
Cohesion: 0.13
Nodes (6): paint_abyss(), paint_noise_gradient(), paint_plasma(), _paint_through(), pyramid_blur(), value_noise()

### Community 37 - ".restyle"
Cohesion: 0.16
Nodes (3): _ComboLists, _StyledComboItems, StyleSignals

### Community 42 - "config_editor.py"
Cohesion: 0.13
Nodes (11): delete_workspace(), drop_unused_labels(), make_workspace(), relist_workspace(), rename_workspace(), workspace_folder(), workspace_labels(), workspace_name_problems() (+3 more)

### Community 43 - "WifiForm"
Cohesion: 0.11
Nodes (4): set_enabled(), set_read_only(), set_text(), WifiForm

### Community 44 - "menu_bar.py"
Cohesion: 0.07
Nodes (7): ButtonGroup, offered_sections(), GoBackToPreviousPage, GoForwardToNextPage, OpenPauseMenu, RefreshCurrentPage, ToggleBookmark

### Community 46 - "HVACChart"
Cohesion: 0.11
Nodes (3): DefenderHVACChart, HVACChart, SniffedHVACChart

### Community 47 - "QWidget"
Cohesion: 0.06
Nodes (8): bar_inset(), _LentPlaceholder, minimized_thickness(), paint_mark(), PeekArrow, _SideStrip, _SideTitle, TabbedPane

### Community 48 - "MetaStatus"
Cohesion: 0.10
Nodes (4): StatusBuffer, MetaStatus, Notice, read()

### Community 54 - "frame_callback"
Cohesion: 0.15
Nodes (9): _edge_distance(), display_name(), draw_arrow(), draw_chip(), draw_label(), frame_callback(), label_size(), place() (+1 more)

### Community 55 - "HostModal"
Cohesion: 0.16
Nodes (5): HostModal, autosave(), autosave(), reset_all(), shown()

### Community 57 - "style.py"
Cohesion: 0.11
Nodes (12): button_radius(), gradient_points(), is_hex(), mode_info(), _old_palette(), read_gradient(), read_theme(), resolve_materials() (+4 more)

### Community 58 - "Wifi"
Cohesion: 0.11
Nodes (5): _list_item(), Wifi, finish(), on_notification(), on_notification()

### Community 64 - "FadeIn"
Cohesion: 0.14
Nodes (3): DesktopFade, FadeIn, FadeOut

### Community 69 - "SlidersForm"
Cohesion: 0.12
Nodes (5): push_submarine_settings(), submarine_settings_synced(), ShiftWheelSlider, SlidersForm, slider_callback()

### Community 71 - "channels/__init__.py"
Cohesion: 0.09
Nodes (4): _default_gateway_ip(), _is_global(), NetworkGraph, PacketBuffer

### Community 80 - "ContextManager"
Cohesion: 0.11
Nodes (3): ContextManager, NotFound, follow_theme()

### Community 83 - "wifi_windows.py"
Cohesion: 0.10
Nodes (18): DOT11_SSID, GUID, _guid_bytes(), WLAN_ASSOCIATION_ATTRIBUTES, WLAN_AVAILABLE_NETWORK, WLAN_AVAILABLE_NETWORK_LIST, WLAN_CONNECTION_ATTRIBUTES, WLAN_CONNECTION_NOTIFICATION_DATA (+10 more)

### Community 84 - "BaseForm"
Cohesion: 0.06
Nodes (11): _Gaps, Scrollable, BaseForm, APTunnelForm, ArpForm, DosForm, EncryptionForm, KalmanForm (+3 more)

### Community 88 - "confirm_dialog"
Cohesion: 0.07
Nodes (7): DeleteAllUserData, DeleteAllWorkspaceSavedData, SavePacketColumnsAsDefault, ask_to_quit(), QuitApplication, ResetCurrentPageToDefaults, confirm_dialog()

### Community 90 - "filter_overlay.py"
Cohesion: 0.11
Nodes (14): conjugate(), empty_state(), Field, FilterError, join_pair(), normal_value(), parse(), Parser (+6 more)

### Community 91 - "_base_button.py"
Cohesion: 0.11
Nodes (6): open_in_browser(), OpenAccessPointConfigInBrowser, OpenProjectRepository, ReportAnIssue, OpenSettingsPage, StreamPcapIntoPacketBuffer

### Community 94 - "WindowBarButton"
Cohesion: 0.10
Nodes (5): SquareButtons, toggle_maximized(), WindowBarButton, WindowControls, WindowDrag

### Community 95 - "widgets/__init__.py"
Cohesion: 0.04
Nodes (10): NetworkDiagramCanvas, StripChart, TextArea, panel(), Builder, Builder, Builder, _DrawerLayout (+2 more)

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

### Community 115 - "_ZoomButton"
Cohesion: 0.17
Nodes (4): ResetZoom, _ZoomButton, ZoomIn, ZoomOut

### Community 119 - "SectionCard"
Cohesion: 0.14
Nodes (3): CategoryChip, checkbox(), SectionCard

### Community 121 - "ap_commands.py"
Cohesion: 0.13
Nodes (11): _hvac_send(), push_hvac_settings(), read_hvac_state(), set_hvac_kalman(), set_kalman(), set_submarine_kalman(), HVACFlagsForm, SubmarineFlagsForm (+3 more)

### Community 122 - ".fill"
Cohesion: 0.23
Nodes (9): page_tokens(), build_nav(), go(), on_filter(), refresh(), render(), shown(), start() (+1 more)

### Community 123 - "QWidget"
Cohesion: 0.17
Nodes (3): Layer, PageTransition, TransitionOverlay

### Community 124 - "_Dim"
Cohesion: 0.14
Nodes (3): _Dim, _Drawer, _FollowResize

### Community 126 - "window_chrome.py"
Cohesion: 0.18
Nodes (5): bar_button_height(), draw_window_bar_line(), _Strip, window_bar_height(), window_bar_room()

### Community 131 - "Canvas"
Cohesion: 0.10
Nodes (6): Canvas, DefenderWorldMap, House, WorldMap, Builder, is_on()

### Community 134 - "Builder"
Cohesion: 0.06
Nodes (5): Builder, Builder, Builder, Builder, Builder

### Community 135 - "submarine_mode"
Cohesion: 0.18
Nodes (8): ap_tunnel_enabled(), ap_tunnel_key(), encryption_enabled(), set_ap_tunnel(), set_encryption(), submarine_mode(), start_encryption(), stop_encryption()

### Community 137 - "context_manager.py"
Cohesion: 0.06
Nodes (5): AnimationManager, CallbackRegistry, ClickManager, _GlobalClickFilter, PreferencesData

### Community 141 - "RecordFilter"
Cohesion: 0.15
Nodes (3): decode(), header(), RecordFilter

### Community 144 - "MaterialEditorPopup"
Cohesion: 0.10
Nodes (3): MaterialEditor, preview(), MaterialEditorPopup

### Community 147 - "VariableModal"
Cohesion: 0.20
Nodes (3): VariableModal, autosave(), reset_all()

### Community 151 - ".__init__"
Cohesion: 0.12
Nodes (5): status(), kind_color(), clicked(), sheet(), session_stamp()

### Community 155 - "Wifi"
Cohesion: 0.09
Nodes (7): _in_nm_context(), Wifi, finish(), on_activated(), on_state_changed(), on_timeout(), cached()

### Community 156 - ".strip_chart_layout"
Cohesion: 0.20
Nodes (4): choose_time_step(), decimals_for_step(), format_max_decimals(), format_tick()

### Community 159 - "paint_panel"
Cohesion: 0.09
Nodes (4): _Peek, blurred_shape(), paint_panel(), surface_shadow()

### Community 161 - "Attack"
Cohesion: 0.18
Nodes (3): Attack, PreAttack, toggle_IP_Forward

### Community 166 - ".record"
Cohesion: 0.17
Nodes (3): action(), mark(), poll()

### Community 169 - "IP Forwarding"
Cohesion: 0.40
Nodes (4): IP Forwarding, Linux, macOS / other systems, Windows

### Community 172 - "time"
Cohesion: 0.27
Nodes (3): copy_screenshot(), grab_window(), save_screenshot()

### Community 174 - "combined.py"
Cohesion: 0.33
Nodes (3): align_decimals(), format_number(), fraction_width()

### Community 175 - "._scan_for_networks"
Cohesion: 0.36
Nodes (4): finish(), on_last_scan_changed(), on_scanned(), on_timeout()

### Community 176 - "Install NMap"
Cohesion: 0.50
Nodes (3): Fix, Install NMap, Still not found?

### Community 179 - "NMap Scan Failed"
Cohesion: 0.50
Nodes (3): Common causes, NMap Scan Failed, Then

### Community 180 - "Wi-Fi Control Unavailable"
Cohesion: 0.50
Nodes (3): Linux, Wi-Fi Control Unavailable, Windows

### Community 181 - "record_schema.py"
Cohesion: 0.33
Nodes (4): link_of(), packet(), packet_from_meta(), raw_bytes()

### Community 187 - "ButtonModal"
Cohesion: 0.14
Nodes (6): SelectColorTheme, EditModelStyle, EditStripChartStyle, is_checked(), SettingsOverlayButton, ButtonModal

### Community 191 - ".__init__"
Cohesion: 0.36
Nodes (3): hvac_kalman_enabled(), kalman_enabled(), submarine_kalman_enabled()

### Community 193 - ".authored_weights"
Cohesion: 0.33
Nodes (3): valid(), walk(), walk()

### Community 196 - "Cyber-ICS Training Platform"
Cohesion: 0.22
Nodes (6): graphify, Cyber-ICS Training Platform, Intended use, Prebuilt Windows exe, Repository layout, The game lives in [`game/`](game/)

### Community 208 - "walk"
Cohesion: 0.10
Nodes (6): visit(), DropTarget, is_split(), tidy(), panel_ids(), walk()

### Community 209 - "Table"
Cohesion: 0.29
Nodes (4): Table, fill_order(), key(), spread_order()

### Community 214 - "os"
Cohesion: 0.07
Nodes (6): build_name(), main(), write_build_info(), flush(), flush_all(), run()

### Community 224 - "toasts.py"
Cohesion: 0.38
Nodes (3): _escape(), open_notice(), MarkdownModal

### Community 228 - "docking.py"
Cohesion: 0.13
Nodes (13): add_tab(), drain_evenly(), find(), from_tree(), split(), leaf(), move_panel(), new_id() (+5 more)

### Community 229 - "important_buttons/__init__.py"
Cohesion: 0.04
Nodes (24): AbortAllNetworkActions, ImportantButton, ClearAllCapturedBufferData, ClearModbusAndModelData, ClearNetworkHosts, ClearPacketConsole, ClearSavedWorkspaceInputs, CopyScreenshot (+16 more)

### Community 235 - "NMapper"
Cohesion: 0.11
Nodes (4): NetFilterQueue, NMapper, InterfaceManager, job()

### Community 251 - "CheckboxOverlay"
Cohesion: 0.07
Nodes (11): ListZone, PanelButton, CheckboxOverlay, form_order(), ChooseShownDefenderFlagForms, ChooseShownDefenderModbusForms, ChooseShownModbusTableForms, ChooseShownNetworkActionForms (+3 more)

## Knowledge Gaps
- **161 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ContextManager` connect `ContextManager` to `Canvas`, `save_layout_as_default.py`, `context_manager.py`, `.__init__`, `ProcessManager`, `ShiftWheel`, `PacketColumnsModal`, `Style`, `Process`, `background.py`, `LocalizationManager`, `config_editor.py`, `menu_bar.py`, `time`, `combined.py`, `Preferences`, `PageManager`, `Performance`, `style.py`, `Toasts`, `ButtonModal`, `KeyBinds`, `Router`, `InputManager`, `channels/__init__.py`, `.discover`, `BaseForm`, `confirm_dialog`, `filter_overlay.py`, `_base_button.py`, `widgets/__init__.py`, `toasts.py`, `docking.py`, `important_buttons/__init__.py`, `configure_this_workspace.py`, `LinkToPage`, `Json`, `ModbusBuffer`, `SmoothWheel`, `ap_commands.py`, `CheckboxOverlay`, `window_chrome.py`?**
  _High betweenness centrality (0.251) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `ContextManager` (e.g. with `AnimationManager` and `ClickManager`) actually correct?**
  _`ContextManager` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `.__init__` be split into smaller, more focused modules?**
  _Cohesion score 0.10507246376811594 - nodes in this community are weakly interconnected._
- **Why does `Style` connect `Style` to `.restyle`, `.theme_family`, `context_manager.py`, `.save_theme`, `.lift_button`, `.__init__`, `ButtonModal`, `menu_bar.py`, `ContextManager`, `._build_stylesheet`, `_DressedWidgets`, `Overlay`, `.setting`, `style.py`, `SettingsSection`, `_base_button.py`?**
  _High betweenness centrality (0.087) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Style` (e.g. with `ContextManager` and `SettingsSection`) actually correct?**
  _`Style` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `.label` be split into smaller, more focused modules?**
  _Cohesion score 0.09411764705882353 - nodes in this community are weakly interconnected._
- **Why does `Draw` connect `Draw` to `.__init__`, `Camera`, `.arrow`, `Canvas`, `._draw_line`, `ContextManager`, `.circle`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._