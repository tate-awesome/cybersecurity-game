# Graph Report - cybersecurity-game  (2026-12-05)

## Corpus Check
- 318 files · ~276,431 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 32 file(s) not represented in the graph (top: .ino 8, .pcap 5, .pcapng 4)

## Summary
- 4973 nodes · 10379 edges · 235 communities (83 shown, 152 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 512 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `25ea80e0`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Canvas
- .label
- VisualPalette
- MetaPacket
- columns_overlay.py
- describe.py
- geometry.py
- .setText
- Footer
- FilterModal
- Panes
- Dev/Host_API.py
- ToastCard
- ._build_stylesheet
- time
- NetworkMesh
- Prod/Host_API.py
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
- Process
- MaterialEditorPopup
- Draw
- Style
- ConfigEditor
- DockArea
- LocalizationManager
- config_editor.py
- WifiForm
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
- HostModal
- Performance
- style.py
- Wifi
- TabStrip
- Modify
- KeyBinds
- Router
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
- Page
- ContextManager
- SettingsPage
- DragHandle
- wifi_windows.py
- BaseForm
- FlowLayout
- ListZone
- confirm_dialog
- Draw
- packet_filter.py
- PopupEntrance
- PauseMenu
- .__init__
- menu_bar.py
- Scanlines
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
- .fixed_width_wrapper
- _Grip
- ToggleButton
- ModbusBuffer
- _Chip
- GrowingButton
- SmoothWheel
- SectionCard
- StripChartBase
- ap_commands.py
- .fill
- QWidget
- pause_menu.py
- .integer
- _RightZoneRoom
- Report
- MenuBar
- Denier
- QRect
- Builder
- WorkspaceChip
- PacketTreeview
- Builder
- NoteCache
- Replay
- AnimationManager
- APPoller
- WorkspaceSelectPage
- NetFilterQueue
- PopupWindow
- MaterialEditor
- .refresh_usage
- .__init__
- _Gaps
- .__init__
- ProcessManager
- MitmTable
- .__init__
- ShiftWheel
- .__init__
- Wifi
- time_core/draw.py
- .__init__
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
- pathlib
- screenshot.py
- .arrow
- align_decimals
- ._scan_for_networks
- Install NMap
- .play
- HideEffect
- NMap Scan Failed
- Wi-Fi Control Unavailable
- DragPayload
- .save_current_page
- PageManager
- .prepare_page_config
- Toasts
- ButtonModal
- flusher.py
- BuildInfo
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
- MetaStatus
- NFQ Error
- No Network Connection
- walk
- No Wi-Fi Adapter
- Sniffer Didn't Start
- ModalWindow
- sys
- Wi-Fi Connection Failed
- ModeForm
- Network Not Found
- No Saved Connection
- .__init__
- Wi-Fi Is Off
- WinDivert Couldn't Open
- _DrawerLayout
- DenseMesh
- docking.py
- important_buttons/__init__.py
- PreferencesData
- NMapper
- fade_in
- .run_tool
- TitleMenu
- CheckboxOverlay

## God Nodes (most connected - your core abstractions)
1. `ContextManager` - 142 edges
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

## Communities (235 total, 152 thin omitted)

### Community 0 - "Canvas"
Cohesion: 0.07
Nodes (7): Canvas, frame_callback(), sprite(), sprite_enabled(), frame_callback(), sprite(), sprite_enabled()

### Community 2 - "VisualPalette"
Cohesion: 0.12
Nodes (8): draw_vessel(), paint_abyss(), paint_noise_gradient(), paint_plasma(), _paint_through(), value_noise(), draw_glow(), VisualPalette

### Community 3 - "MetaPacket"
Cohesion: 0.07
Nodes (5): Channel, Transaction, TransactionManager, MetaPacket, Builder

### Community 7 - "columns_overlay.py"
Cohesion: 0.08
Nodes (10): tooltip(), column_position(), is_column_available(), shown_columns(), tray_columns(), SavePacketColumnsAsDefault, _SaveLayoutAsDefault, SaveLayoutShapeAsDefault (+2 more)

### Community 8 - "describe.py"
Cohesion: 0.07
Nodes (29): dhcp_type(), dns_answers(), dns_question(), endpoints(), frame_kind(), handshake_message(), info(), is_dot11_control() (+21 more)

### Community 9 - "geometry.py"
Cohesion: 0.13
Nodes (6): apply_scale_about(), get_arc_points(), get_bearing(), rotate(), scale(), translate()

### Community 11 - ".setText"
Cohesion: 0.07
Nodes (5): OpenFavoritePage, ResetZoom, _ZoomButton, ZoomIn, ZoomOut

### Community 12 - "Footer"
Cohesion: 0.09
Nodes (3): Footer, local_ip(), set_text()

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
Cohesion: 0.14
Nodes (3): NoticeContent, _Swallowed, ToastCard

### Community 20 - "Prod/Host_API.py"
Cohesion: 0.21
Nodes (7): api_data(), dashboard(), _parse_packet(), receive_data(), send_command(), set_encryption(), status()

### Community 22 - "NewWorkspaceDialog"
Cohesion: 0.13
Nodes (3): DeleteWorkspaceDialog, NewWorkspaceDialog, RenameWorkspaceDialog

### Community 23 - "SessionRecorder"
Cohesion: 0.06
Nodes (14): dissect(), link_of(), action(), decode(), dumps(), header(), mark(), packet() (+6 more)

### Community 24 - "WorkspaceSorter"
Cohesion: 0.09
Nodes (4): WorkspaceSorter, delete(), create(), rename()

### Community 26 - "SettingsSection"
Cohesion: 0.10
Nodes (6): checked_value(), is_checked(), SettingsSection, save(), save(), on_change()

### Community 27 - "DefenderStatusBuffer"
Cohesion: 0.07
Nodes (4): DefenderMapBuffer, APCommand, DefenderStatusBuffer, _PollUnpacker

### Community 29 - "PacketColumnsModal"
Cohesion: 0.13
Nodes (4): RowZone, column_category(), PacketColumnsModal, autosave()

### Community 31 - "FindBar"
Cohesion: 0.09
Nodes (3): FindBar, walk(), FindField

### Community 34 - "Process"
Cohesion: 0.05
Nodes (5): git(), NetFilterQueueBaseClass, Process, FileStream, RetentionPolicy

### Community 42 - "config_editor.py"
Cohesion: 0.11
Nodes (13): conjugate(), quote(), delete_workspace(), drop_unused_labels(), make_workspace(), relist_workspace(), rename_workspace(), workspace_folder() (+5 more)

### Community 43 - "WifiForm"
Cohesion: 0.11
Nodes (4): set_enabled(), set_read_only(), set_text(), WifiForm

### Community 46 - "HVACChart"
Cohesion: 0.10
Nodes (4): DefenderHVACChart, follow_theme(), HVACChart, SniffedHVACChart

### Community 47 - "QWidget"
Cohesion: 0.10
Nodes (3): _LentPlaceholder, _SideStrip, TabbedPane

### Community 48 - "Buffer"
Cohesion: 0.08
Nodes (3): Buffer, StatusBuffer, Notice

### Community 50 - "CombinedTable"
Cohesion: 0.06
Nodes (9): Table, fill_order(), key(), spread_order(), VariableModal, autosave(), reset_all(), CombinedTable (+1 more)

### Community 53 - "Overlay"
Cohesion: 0.05
Nodes (5): Overlay, _reopen_key(), reopen_overlays(), _shown_triggers(), take_open_overlays()

### Community 54 - "frame_callback"
Cohesion: 0.15
Nodes (9): _edge_distance(), display_name(), draw_arrow(), draw_chip(), draw_label(), frame_callback(), label_size(), place() (+1 more)

### Community 55 - "HostModal"
Cohesion: 0.15
Nodes (5): HostModal, autosave(), autosave(), reset_all(), shown()

### Community 57 - "style.py"
Cohesion: 0.09
Nodes (14): _StyledComboItems, StyleSignals, button_radius(), gradient_points(), is_hex(), mode_info(), _old_palette(), read_gradient() (+6 more)

### Community 58 - "Wifi"
Cohesion: 0.11
Nodes (5): _list_item(), Wifi, finish(), on_notification(), on_notification()

### Community 59 - "TabStrip"
Cohesion: 0.09
Nodes (4): paint_mark(), PeekArrow, _SideTitle, TabStrip

### Community 64 - "FadeIn"
Cohesion: 0.14
Nodes (3): DesktopFade, FadeIn, FadeOut

### Community 67 - ".leaf"
Cohesion: 0.13
Nodes (3): add(), click(), sync()

### Community 69 - "SlidersForm"
Cohesion: 0.12
Nodes (5): push_submarine_settings(), submarine_settings_synced(), ShiftWheelSlider, SlidersForm, slider_callback()

### Community 71 - "PacketBuffer"
Cohesion: 0.08
Nodes (3): _default_gateway_ip(), NetworkGraph, PacketBuffer

### Community 79 - "Page"
Cohesion: 0.21
Nodes (3): WorkspacePage, NotFound, Page

### Community 80 - "ContextManager"
Cohesion: 0.07
Nodes (15): ContextManager, DefenderWorldMap, House, NetworkDiagramCanvas, StripChart, WorldMap, form_order(), Scrollable (+7 more)

### Community 83 - "wifi_windows.py"
Cohesion: 0.12
Nodes (17): DOT11_SSID, GUID, _guid_bytes(), WLAN_ASSOCIATION_ATTRIBUTES, WLAN_AVAILABLE_NETWORK, WLAN_AVAILABLE_NETWORK_LIST, WLAN_CONNECTION_ATTRIBUTES, WLAN_CONNECTION_NOTIFICATION_DATA (+9 more)

### Community 84 - "BaseForm"
Cohesion: 0.09
Nodes (18): BaseForm, FlagsForm, HVACFlagsForm, SubmarineFlagsForm, HVACKalmanToggleForm, KalmanToggleForm, SubmarineKalmanToggleForm, HVACSlidersForm (+10 more)

### Community 88 - "confirm_dialog"
Cohesion: 0.07
Nodes (8): ClearSavedWorkspaceInputs, DeleteAllUserData, DeleteAllWorkspaceSavedData, ask_to_quit(), QuitApplication, ResetSavedWorkspaceLayout, WorkspaceSaveResetButton, confirm_dialog()

### Community 90 - "packet_filter.py"
Cohesion: 0.13
Nodes (11): empty_state(), Field, FilterError, join_pair(), normal_value(), parse(), Parser, split_outside_quotes() (+3 more)

### Community 94 - "menu_bar.py"
Cohesion: 0.05
Nodes (19): bar_inset(), minimized_thickness(), bare_icon(), global_buttons(), icon_button(), open_notice(), bar_button_height(), CornerControls (+11 more)

### Community 96 - "Camera"
Cohesion: 0.10
Nodes (6): affine(), Camera, padded_fit_uniform(), padded_fit_uniform_reverse(), zoom_and_pan(), zoom_and_pan_reverse()

### Community 99 - "palette_generator.py"
Cohesion: 0.24
Nodes (9): _at_lightness(), borders(), contrast(), generate(), _hex(), _hls(), inset(), lightness() (+1 more)

### Community 101 - "compile_filter"
Cohesion: 0.14
Nodes (9): compile_filter(), build(), between(), side(), end(), end_matches(), nickname(), is_broadcast() (+1 more)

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
Cohesion: 0.07
Nodes (3): HouseBuffer, ModbusBuffer, MapBuffer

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
Cohesion: 0.05
Nodes (9): GoBackToPreviousPage, GoForwardToNextPage, OpenPauseMenu, ToggleBookmark, ShowHelpMessage, _Dim, _Drawer, _FollowResize (+1 more)

### Community 132 - "WorkspaceChip"
Cohesion: 0.16
Nodes (3): CategoryChip, checkbox(), WorkspaceChip

### Community 137 - "AnimationManager"
Cohesion: 0.07
Nodes (4): AnimationManager, CallbackRegistry, ClickManager, _GlobalClickFilter

### Community 138 - "APPoller"
Cohesion: 0.07
Nodes (3): APPoller, Sniffer, Loader

### Community 151 - ".__init__"
Cohesion: 0.14
Nodes (3): kind_color(), sheet(), session_stamp()

### Community 155 - "Wifi"
Cohesion: 0.08
Nodes (7): _in_nm_context(), Wifi, finish(), on_activated(), on_state_changed(), on_timeout(), cached()

### Community 156 - "time_core/draw.py"
Cohesion: 0.12
Nodes (6): choose_time_step(), decimals_for_step(), format_max_decimals(), format_tick(), nice_number(), nice_ticks()

### Community 158 - "QuickChoice"
Cohesion: 0.06
Nodes (7): ButtonGroup, offered_sections(), align_labels(), QuickChoice, SelectBackground, SelectColorTheme, background_choices()

### Community 159 - "paint_panel"
Cohesion: 0.09
Nodes (4): _Peek, blurred_shape(), paint_panel(), surface_shadow()

### Community 160 - "MainWindow"
Cohesion: 0.07
Nodes (3): MainWindow, NativeFrame, WindowEdges

### Community 161 - "Attack"
Cohesion: 0.18
Nodes (3): Attack, PreAttack, toggle_IP_Forward

### Community 169 - "IP Forwarding"
Cohesion: 0.40
Nodes (4): IP Forwarding, Linux, macOS / other systems, Windows

### Community 172 - "screenshot.py"
Cohesion: 0.33
Nodes (3): copy_screenshot(), grab_window(), save_screenshot()

### Community 175 - "._scan_for_networks"
Cohesion: 0.36
Nodes (4): finish(), on_last_scan_changed(), on_scanned(), on_timeout()

### Community 176 - "Install NMap"
Cohesion: 0.50
Nodes (3): Fix, Install NMap, Still not found?

### Community 177 - ".play"
Cohesion: 0.60
Nodes (3): covered(), settle(), uncovered()

### Community 179 - "NMap Scan Failed"
Cohesion: 0.50
Nodes (3): Common causes, NMap Scan Failed, Then

### Community 180 - "Wi-Fi Control Unavailable"
Cohesion: 0.50
Nodes (3): Linux, Wi-Fi Control Unavailable, Windows

### Community 187 - "ButtonModal"
Cohesion: 0.08
Nodes (8): RefreshCurrentPage, EditModelStyle, EditStripChartStyle, EditWorkspaceAvailability, RefreshAndCloseOverlay, SelectRegisterPreset, SettingsOverlayButton, ButtonModal

### Community 188 - "flusher.py"
Cohesion: 0.83
Nodes (3): flush(), flush_all(), run()

### Community 193 - ".authored_weights"
Cohesion: 0.33
Nodes (3): valid(), walk(), walk()

### Community 196 - "Cyber-ICS Training Platform"
Cohesion: 0.22
Nodes (6): graphify, Cyber-ICS Training Platform, Intended use, Prebuilt Windows exe, Repository layout, The game lives in [`game/`](game/)

### Community 208 - "walk"
Cohesion: 0.13
Nodes (4): visit(), is_split(), panel_ids(), walk()

### Community 214 - "sys"
Cohesion: 0.12
Nodes (3): build_name(), main(), write_build_info()

### Community 228 - "docking.py"
Cohesion: 0.12
Nodes (14): add_tab(), drain_evenly(), find(), from_tree(), split(), leaf(), move_panel(), new_id() (+6 more)

### Community 229 - "important_buttons/__init__.py"
Cohesion: 0.03
Nodes (31): AbortAllNetworkActions, ImportantButton, open_in_browser(), ClearAllCapturedBufferData, ClearModbusAndModelData, ClearNetworkHosts, ClearPacketConsole, ConfigureThisWorkspace (+23 more)

### Community 235 - "NMapper"
Cohesion: 0.14
Nodes (3): NMapper, InterfaceManager, job()

### Community 247 - "TitleMenu"
Cohesion: 0.15
Nodes (3): TitlePage, TitleFooter, TitleMenu

### Community 251 - "CheckboxOverlay"
Cohesion: 0.07
Nodes (7): PanelButton, CheckboxOverlay, ChooseShownDefenderFlagForms, ChooseShownDefenderModbusForms, ChooseShownModbusTableForms, ChooseShownNetworkActionForms, ChooseShownPacketConsoleColumns

## Knowledge Gaps
- **152 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ContextManager` connect `ContextManager` to `VisualPalette`, `columns_overlay.py`, `AnimationManager`, `.setText`, `time`, `ProcessManager`, `ShiftWheel`, `time_core/draw.py`, `QuickChoice`, `.start_session`, `Process`, `Style`, `LocalizationManager`, `config_editor.py`, `screenshot.py`, `Preferences`, `Overlay`, `PageManager`, `Performance`, `style.py`, `Toasts`, `ButtonModal`, `KeyBinds`, `Router`, `InputManager`, `.discover`, `.reload_preferences`, `Page`, `BaseForm`, `confirm_dialog`, `menu_bar.py`, `docking.py`, `important_buttons/__init__.py`, `Json`, `SmoothWheel`, `pause_menu.py`?**
  _High betweenness centrality (0.244) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `ContextManager` (e.g. with `AnimationManager` and `ClickManager`) actually correct?**
  _`ContextManager` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `Canvas` be split into smaller, more focused modules?**
  _Cohesion score 0.07394957983193277 - nodes in this community are weakly interconnected._
- **Why does `Style` connect `Style` to `.start_session`, `.material`, `important_buttons/__init__.py`, `.theme_family`, `.save_theme`, `.lift_button`, `.setText`, `ContextManager`, `._build_stylesheet`, `_DressedWidgets`, `Overlay`, `.setting`, `style.py`, `SettingsSection`, `ButtonModal`, `menu_bar.py`?**
  _High betweenness centrality (0.085) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Style` (e.g. with `ContextManager` and `SettingsSection`) actually correct?**
  _`Style` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `.label` be split into smaller, more focused modules?**
  _Cohesion score 0.08708708708708708 - nodes in this community are weakly interconnected._
- **Why does `Draw` connect `Draw` to `Canvas`, `Camera`, `.rect`, `._draw_text`, `.arrow`, `ContextManager`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._