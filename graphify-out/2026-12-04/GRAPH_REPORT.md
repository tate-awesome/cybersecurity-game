# Graph Report - cybersecurity-game  (2026-12-04)

## Corpus Check
- 313 files · ~274,682 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 32 file(s) not represented in the graph (top: .ino 8, .pcap 5, .pcapng 4)

## Summary
- 4895 nodes · 10235 edges · 245 communities (85 shown, 160 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 508 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e68eea11`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- .__init__
- FooterModal
- Visual
- MetaPacket
- .__init__
- save_layout_as_default.py
- describe.py
- geometry.py
- Style
- columns_overlay.py
- Footer
- FilterModal
- Panes
- Dev/Host_API.py
- ToastCard
- ._build_stylesheet
- WindowControls
- NetworkMesh
- bare_icon
- VisualBackground
- NewWorkspaceDialog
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
- .apply_theme
- Process
- .material
- Draw
- ChoiceList
- ConfigEditor
- DockArea
- LocalizationManager
- .save_theme
- config_editor.py
- WifiForm
- pyside6_qtwidgets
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
- themes.py
- Wifi
- TabStrip
- Modify
- KeyBinds
- Router
- ModbusBuffer
- FadeIn
- DropZone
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
- FlowLayout
- BaseForm
- SettingsPage
- DragHandle
- wifi_windows.py
- _Dim
- VisualPalette
- .build_tabs
- confirm_dialog
- Draw
- packet_filter.py
- NoteCache
- PauseMenu
- window_chrome.py
- ContextManager
- Camera
- NoteBrowser
- VectorField
- palette_generator.py
- .build_summary
- compile_filter
- WindowEdges
- MaterialEditorPopup
- .refill
- SummaryDrawer
- .collect
- Json
- ._draw_line
- ComboColumn
- .fixed_width_wrapper
- _Grip
- ToggleButton
- threading
- Canvas
- GrowingButton
- SmoothWheel
- SectionCard
- StripChartBase
- ap_commands.py
- .fill
- QWidget
- SettingsSection
- _base_button.py
- Report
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
- NetFilterQueue
- PopupWindow
- MaterialEditor
- .__init__
- VariableModal
- APPoller
- ProcessManager
- MitmTable
- .__init__
- ShiftWheel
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
- WorkspaceSaveResetButton
- Proximity
- Scanlines
- StatusBell
- IP Forwarding
- .integer
- .__init__
- _RightZoneRoom
- combined.py
- Paths
- Install NMap
- .build_description_tab
- NMap Scan Failed
- Wi-Fi Control Unavailable
- .save_current_page
- PageManager
- .prepare_page_config
- Toasts
- ButtonModal
- open_favorite_page.py
- .theme_info
- .arrow
- ConfigureThisWorkspace
- .label
- .authored_weights
- Can't Reach the Access Point
- Cyber-ICS Training Platform
- Host Not Found
- ARP Spoof Error
- LinkToPage
- PooledCanvasMixin
- Capture File Error
- draw_glow
- DoS Attack Didn't Start
- .button
- NFQ Error
- No Network Connection
- walk
- Table
- No Wi-Fi Adapter
- Sniffer Didn't Start
- ModalWindow
- os
- Wi-Fi Connection Failed
- Scrim
- Network Not Found
- No Saved Connection
- .__init__
- Wi-Fi Is Off
- WinDivert Couldn't Open
- _Drawer
- file_dialog
- Panel
- docking.py
- important_buttons/__init__.py
- DenseMesh
- NMapper
- fade_in
- window_bar_height
- HideEffect
- SelectRegisterPreset
- TitleMenu
- CheckboxOverlay

## God Nodes (most connected - your core abstractions)
1. `ContextManager` - 140 edges
2. `ImportantButton` - 110 edges
3. `Style` - 106 edges
4. `Overlay` - 82 edges
5. `ConfigEditor` - 62 edges
6. `BaseForm` - 62 edges
7. `MetaPacket` - 57 edges
8. `Footer` - 56 edges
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

## Communities (245 total, 160 thin omitted)

### Community 0 - ".__init__"
Cohesion: 0.11
Nodes (6): frame_callback(), sprite(), sprite_enabled(), frame_callback(), sprite(), sprite_enabled()

### Community 2 - "Visual"
Cohesion: 0.09
Nodes (7): draw_vessel(), paint_abyss(), paint_noise_gradient(), paint_plasma(), _paint_through(), value_noise(), Visual

### Community 3 - "MetaPacket"
Cohesion: 0.07
Nodes (5): Channel, Transaction, TransactionManager, MetaPacket, Builder

### Community 7 - "save_layout_as_default.py"
Cohesion: 0.11
Nodes (5): _SaveLayoutAsDefault, SaveLayoutShapeAsDefault, SaveLayoutWeightsAsDefault, ShowHelpMessage, message()

### Community 8 - "describe.py"
Cohesion: 0.06
Nodes (31): dhcp_type(), dns_answers(), dns_question(), endpoints(), frame_kind(), handshake_message(), info(), is_dot11_control() (+23 more)

### Community 9 - "geometry.py"
Cohesion: 0.13
Nodes (6): apply_scale_about(), get_arc_points(), get_bearing(), rotate(), scale(), translate()

### Community 11 - "columns_overlay.py"
Cohesion: 0.29
Nodes (4): column_position(), is_column_available(), shown_columns(), tray_columns()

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
Cohesion: 0.15
Nodes (3): NoticeContent, _Swallowed, ToastCard

### Community 22 - "NewWorkspaceDialog"
Cohesion: 0.15
Nodes (3): DeleteWorkspaceDialog, NewWorkspaceDialog, RenameWorkspaceDialog

### Community 23 - "SessionRecorder"
Cohesion: 0.06
Nodes (11): action(), decode(), dumps(), header(), mark(), packet(), packet_from_meta(), poll() (+3 more)

### Community 24 - "WorkspaceSorter"
Cohesion: 0.10
Nodes (4): WorkspaceSorter, delete(), create(), rename()

### Community 26 - "SettingsSection"
Cohesion: 0.12
Nodes (5): is_checked(), SettingsSection, save(), save(), on_change()

### Community 28 - "QWidget"
Cohesion: 0.11
Nodes (3): is_switch(), SettingCell, TopLayout

### Community 29 - "PacketColumnsModal"
Cohesion: 0.14
Nodes (3): column_category(), PacketColumnsModal, autosave()

### Community 31 - "FindBar"
Cohesion: 0.09
Nodes (3): FindBar, walk(), FindField

### Community 32 - "App"
Cohesion: 0.12
Nodes (5): App, covered(), settle(), uncovered(), __getattr__()

### Community 34 - "Process"
Cohesion: 0.07
Nodes (4): Buffer, Process, FileStream, RetentionPolicy

### Community 42 - "config_editor.py"
Cohesion: 0.07
Nodes (16): conjugate(), quote(), delete_workspace(), drop_unused_labels(), make_workspace(), relist_workspace(), rename_workspace(), workspace_folder() (+8 more)

### Community 43 - "WifiForm"
Cohesion: 0.08
Nodes (4): set_enabled(), set_read_only(), set_text(), WifiForm

### Community 44 - "pyside6_qtwidgets"
Cohesion: 0.13
Nodes (3): PreferencesData, NotFound, MarkdownModal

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

### Community 57 - "themes.py"
Cohesion: 0.13
Nodes (9): button_radius(), is_hex(), _old_palette(), read_gradient(), read_theme(), resolve_materials(), shade(), style_setting() (+1 more)

### Community 58 - "Wifi"
Cohesion: 0.11
Nodes (6): _list_item(), Wifi, finish(), on_notification(), on_notification(), WLAN_CONNECTION_PARAMETERS

### Community 63 - "ModbusBuffer"
Cohesion: 0.07
Nodes (3): HouseBuffer, ModbusBuffer, MapBuffer

### Community 64 - "FadeIn"
Cohesion: 0.14
Nodes (3): DesktopFade, FadeIn, FadeOut

### Community 65 - "DropZone"
Cohesion: 0.08
Nodes (4): DropZone, _Indicator, ListZone, RowZone

### Community 67 - ".leaf"
Cohesion: 0.13
Nodes (3): add(), click(), sync()

### Community 69 - "SlidersForm"
Cohesion: 0.12
Nodes (5): push_submarine_settings(), submarine_settings_synced(), ShiftWheelSlider, SlidersForm, slider_callback()

### Community 71 - "PacketBuffer"
Cohesion: 0.06
Nodes (4): _default_gateway_ip(), NetworkGraph, PacketBuffer, Loader

### Community 75 - "DefenderModbusBuffer"
Cohesion: 0.07
Nodes (3): DefenderMapBuffer, DefenderModbusBuffer, _PollUnpacker

### Community 80 - "BaseForm"
Cohesion: 0.09
Nodes (17): BaseForm, FlagsForm, HVACFlagsForm, SubmarineFlagsForm, HVACKalmanToggleForm, SubmarineKalmanToggleForm, HVACSlidersForm, SubmarineSlidersForm (+9 more)

### Community 83 - "wifi_windows.py"
Cohesion: 0.12
Nodes (16): DOT11_SSID, GUID, _guid_bytes(), WLAN_ASSOCIATION_ATTRIBUTES, WLAN_AVAILABLE_NETWORK, WLAN_AVAILABLE_NETWORK_LIST, WLAN_CONNECTION_ATTRIBUTES, WLAN_CONNECTION_NOTIFICATION_DATA (+8 more)

### Community 85 - "_Dim"
Cohesion: 0.15
Nodes (3): _Dim, _FollowResize, _OnHide

### Community 88 - "confirm_dialog"
Cohesion: 0.06
Nodes (8): DeleteAllUserData, DeleteAllWorkspaceSavedData, SavePacketColumnsAsDefault, ask_to_quit(), QuitApplication, RefreshCurrentPage, ResetCurrentPageToDefaults, confirm_dialog()

### Community 90 - "packet_filter.py"
Cohesion: 0.13
Nodes (11): empty_state(), Field, FilterError, join_pair(), normal_value(), parse(), Parser, split_outside_quotes() (+3 more)

### Community 94 - "window_chrome.py"
Cohesion: 0.12
Nodes (5): bar_button_height(), SquareButtons, toggle_maximized(), WindowBarButton, WindowDrag

### Community 95 - "ContextManager"
Cohesion: 0.14
Nodes (7): ContextManager, StripChart, Scrollable, ModeForm, Builder, Builder, Builder

### Community 96 - "Camera"
Cohesion: 0.10
Nodes (6): affine(), Camera, padded_fit_uniform(), padded_fit_uniform_reverse(), zoom_and_pan(), zoom_and_pan_reverse()

### Community 99 - "palette_generator.py"
Cohesion: 0.24
Nodes (9): _at_lightness(), borders(), contrast(), generate(), _hex(), _hls(), inset(), lightness() (+1 more)

### Community 101 - "compile_filter"
Cohesion: 0.14
Nodes (9): compile_filter(), build(), between(), side(), end(), end_matches(), nickname(), is_broadcast() (+1 more)

### Community 112 - "_Grip"
Cohesion: 0.15
Nodes (3): _Grip, _SashGrip, _ShadowWatch

### Community 113 - "ToggleButton"
Cohesion: 0.05
Nodes (7): ToggleButton, PausePacketConsole, StreamIncomingPacketsToMcap, ToggleFullscreen, ToggleLightDarkMode, ToggleNetworkGraphRingView, ToggleStripChartAutoFit

### Community 115 - "Canvas"
Cohesion: 0.08
Nodes (6): Canvas, DefenderWorldMap, follow_theme(), House, NetworkDiagramCanvas, WorldMap

### Community 119 - "SectionCard"
Cohesion: 0.14
Nodes (3): CategoryChip, checkbox(), SectionCard

### Community 121 - "ap_commands.py"
Cohesion: 0.11
Nodes (19): ap_tunnel_enabled(), ap_tunnel_key(), encryption_enabled(), encryption_key(), hvac_kalman_enabled(), _hvac_send(), kalman_enabled(), push_hvac_settings() (+11 more)

### Community 122 - ".fill"
Cohesion: 0.23
Nodes (9): page_tokens(), build_nav(), go(), on_filter(), refresh(), render(), shown(), start() (+1 more)

### Community 123 - "QWidget"
Cohesion: 0.17
Nodes (3): Layer, PageTransition, TransitionOverlay

### Community 126 - "_base_button.py"
Cohesion: 0.14
Nodes (5): open_in_browser(), OpenAccessPointConfigInBrowser, OpenProjectRepository, ReportAnIssue, SaveToastPositionAsDefault

### Community 135 - "menu_bar.py"
Cohesion: 0.09
Nodes (6): ButtonGroup, offered_sections(), GoBackToPreviousPage, GoForwardToNextPage, OpenPauseMenu, ToggleBookmark

### Community 137 - "AnimationManager"
Cohesion: 0.07
Nodes (4): AnimationManager, CallbackRegistry, ClickManager, _GlobalClickFilter

### Community 141 - "Prod/Host_API.py"
Cohesion: 0.21
Nodes (7): api_data(), dashboard(), _parse_packet(), receive_data(), send_command(), set_encryption(), status()

### Community 142 - "NetFilterQueue"
Cohesion: 0.10
Nodes (3): NetFilterQueueBaseClass, NetFilterQueue, NetFilterQueue

### Community 147 - "VariableModal"
Cohesion: 0.24
Nodes (3): VariableModal, autosave(), reset_all()

### Community 151 - ".__init__"
Cohesion: 0.11
Nodes (7): status(), _escape(), kind_color(), clicked(), sheet(), open_notice(), session_stamp()

### Community 155 - "Wifi"
Cohesion: 0.07
Nodes (11): _in_nm_context(), Wifi, finish(), on_activated(), on_state_changed(), on_timeout(), cached(), finish() (+3 more)

### Community 156 - ".strip_chart_layout"
Cohesion: 0.18
Nodes (6): choose_time_step(), decimals_for_step(), format_max_decimals(), format_tick(), nice_number(), nice_ticks()

### Community 158 - "select_background.py"
Cohesion: 0.16
Nodes (3): SelectBackground, SelectColorTheme, background_choices()

### Community 159 - "paint_panel"
Cohesion: 0.09
Nodes (4): _Peek, blurred_shape(), paint_panel(), surface_shadow()

### Community 161 - "Attack"
Cohesion: 0.18
Nodes (3): Attack, PreAttack, toggle_IP_Forward

### Community 169 - "IP Forwarding"
Cohesion: 0.40
Nodes (4): IP Forwarding, Linux, macOS / other systems, Windows

### Community 172 - ".__init__"
Cohesion: 0.08
Nodes (3): Builder, Builder, Builder

### Community 174 - "combined.py"
Cohesion: 0.33
Nodes (3): align_decimals(), format_number(), fraction_width()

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
Cohesion: 0.11
Nodes (7): EditModelStyle, EditStripChartStyle, EditWorkspaceAvailability, RefreshAndCloseOverlay, checked_value(), SettingsOverlayButton, ButtonModal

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
Cohesion: 0.06
Nodes (8): build_name(), main(), write_build_info(), flush(), flush_all(), run(), BuildInfo, git()

### Community 226 - "Panel"
Cohesion: 0.04
Nodes (6): panel(), Builder, Builder, is_on(), _DrawerLayout, Panel

### Community 228 - "docking.py"
Cohesion: 0.13
Nodes (13): add_tab(), drain_evenly(), find(), from_tree(), split(), leaf(), move_panel(), new_id() (+5 more)

### Community 229 - "important_buttons/__init__.py"
Cohesion: 0.04
Nodes (22): AbortAllNetworkActions, ImportantButton, ClearAllCapturedBufferData, ClearModbusAndModelData, ClearNetworkHosts, ClearPacketConsole, EditModbusRegisterDisplay, EditNetworkHosts (+14 more)

### Community 235 - "NMapper"
Cohesion: 0.14
Nodes (3): NMapper, InterfaceManager, job()

### Community 242 - "window_bar_height"
Cohesion: 0.14
Nodes (4): draw_window_bar_line(), _Strip, window_bar_height(), window_bar_room()

### Community 247 - "TitleMenu"
Cohesion: 0.12
Nodes (3): TitlePage, TitleFooter, TitleMenu

### Community 251 - "CheckboxOverlay"
Cohesion: 0.09
Nodes (8): PanelButton, CheckboxOverlay, form_order(), ChooseShownDefenderFlagForms, ChooseShownDefenderModbusForms, ChooseShownModbusTableForms, ChooseShownNetworkActionForms, ChooseShownPacketConsoleColumns

## Knowledge Gaps
- **160 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ContextManager` connect `ContextManager` to `Visual`, `menu_bar.py`, `save_layout_as_default.py`, `AnimationManager`, `Style`, `columns_overlay.py`, `ProcessManager`, `ShiftWheel`, `Process`, `WorkspaceSaveResetButton`, `LocalizationManager`, `config_editor.py`, `.start_session`, `pyside6_qtwidgets`, `combined.py`, `Paths`, `Preferences`, `PageManager`, `Performance`, `Toasts`, `ButtonModal`, `open_favorite_page.py`, `KeyBinds`, `Router`, `ConfigureThisWorkspace`, `InputManager`, `LinkToPage`, `.discover`, `BaseForm`, `confirm_dialog`, `window_chrome.py`, `docking.py`, `Json`, `threading`, `Canvas`, `SmoothWheel`, `CheckboxOverlay`, `_base_button.py`?**
  _High betweenness centrality (0.261) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `ContextManager` (e.g. with `AnimationManager` and `ClickManager`) actually correct?**
  _`ContextManager` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `.__init__` be split into smaller, more focused modules?**
  _Cohesion score 0.10507246376811594 - nodes in this community are weakly interconnected._
- **Why does `Style` connect `Style` to `.apply_theme`, `.material`, `.theme_family`, `menu_bar.py`, `.save_theme`, `.start_session`, `pyside6_qtwidgets`, `._build_stylesheet`, `_DressedWidgets`, `Overlay`, `.texture_brush`, `themes.py`, `SettingsSection`, `ButtonModal`, `open_favorite_page.py`, `.theme_info`, `_base_button.py`, `ContextManager`?**
  _High betweenness centrality (0.091) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Style` (e.g. with `ContextManager` and `SettingsSection`) actually correct?**
  _`Style` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `FooterModal` be split into smaller, more focused modules?**
  _Cohesion score 0.11954022988505747 - nodes in this community are weakly interconnected._
- **Why does `Draw` connect `Draw` to `.__init__`, `Camera`, `._draw_line`, `.circle`, `Canvas`, `.arrow`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._