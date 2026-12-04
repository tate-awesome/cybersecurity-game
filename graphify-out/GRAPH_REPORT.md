# Graph Report - cybersecurity-game  (2026-12-04)

## Corpus Check
- 328 files · ~275,781 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 32 file(s) not represented in the graph (top: .ino 8, .pcap 5, .pcapng 4)

## Summary
- 4884 nodes · 10229 edges · 246 communities (81 shown, 165 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 477 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `19e4d518`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pathlib
- .fill_base
- MetaPacket
- PreferencesData
- ProcessManager
- message
- describe.py
- geometry.py
- MapBuffer
- Buffer
- Footer
- FilterModal
- Panes
- Dev/Host_API.py
- MetaStatus
- ._build_stylesheet
- PacketTreeview
- NetworkMesh
- PacketBuffer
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
- .brush
- .material
- Draw
- .restyle
- ConfigEditor
- docking.py
- LocalizationManager
- .save_theme
- widgets/__init__.py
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
- arpy2a.py
- CycleBox
- themes.py
- Camera
- DefenderModbusBuffer
- Constellation
- FlowLayout
- DragHandle
- wifi_windows.py
- DefenderMapBuffer
- VisualPalette
- .build_tabs
- buffer_manager.py
- Draw
- _Chip
- Prod/Host_API.py
- PauseMenu
- .__init__
- pause_menu.py
- Toasts
- Camera
- NoteBrowser
- VectorField
- palette_generator.py
- MaterialEditorPopup
- compile_filter
- .collapsed
- StatusBell
- ContextManager
- SummaryDrawer
- router.py
- Json
- ._draw_text
- ComboColumn
- .fixed_width_wrapper
- .__init__
- SectionCard
- ArpSpoofer
- CheckboxOverlay
- SmoothWheel
- PopupEntrance
- StripChartBase
- ap_commands.py
- .fill
- QWidget
- _Dim
- Scanlines
- ChoiceList
- _PollUnpacker
- .collect
- Denier
- _DropPreview
- .connect_to_saved_wifi
- network_hosts/_builder.py
- Builder
- RefreshCurrentPage
- Replay
- AnimationManager
- GrowingButton
- WorkspaceSelectPage
- Proximity
- MitmTable
- scapy_all
- PopupWindow
- MaterialEditor
- NoteCache
- .build_summary
- core/transforms.py
- APPoller
- sys
- .add_deadspace
- .__init__
- ShiftWheel
- .columnconfigure
- Wifi
- .strip_chart_layout
- bare_icon
- Builder
- paint_panel
- MainWindow
- TitleMenu
- Master
- Slave
- Paths
- Visual
- SettingsSection
- IP Forwarding
- ToggleLightDarkMode
- _MapCanvas
- Builder
- .integer
- TitlePage
- Install NMap
- Loader
- NMap Scan Failed
- Wi-Fi Control Unavailable
- .save_current_page
- PageManager
- .prepare_page_config
- Overlay
- DragPayload
- ViewPort
- ToggleButton
- _OnHide
- frame_callback
- .authored_weights
- Can't Reach the Access Point
- Cyber-ICS Training Platform
- Host Not Found
- ARP Spoof Error
- _RightZoneRoom
- PooledCanvasMixin
- Capture File Error
- DoS Attack Didn't Start
- ._scan_for_networks
- NFQ Error
- No Network Connection
- DockArea
- Table
- No Wi-Fi Adapter
- Sniffer Didn't Start
- frame_callback
- os
- Wi-Fi Connection Failed
- ModalWindow
- Network Not Found
- No Saved Connection
- Scrim
- Wi-Fi Is Off
- WinDivert Couldn't Open
- .__init__
- menu_bar.py
- pyside6_qtwidgets
- .build_description_tab
- important_buttons/__init__.py
- _DrawerLayout
- Channel
- modbus_function
- Report
- fade_in
- _FollowResize
- TitleFooter
- MenuBar

## God Nodes (most connected - your core abstractions)
1. `ContextManager` - 145 edges
2. `ImportantButton` - 112 edges
3. `Style` - 106 edges
4. `Overlay` - 82 edges
5. `ConfigEditor` - 62 edges
6. `MenuBar` - 62 edges
7. `BaseForm` - 62 edges
8. `MetaPacket` - 57 edges
9. `DockArea` - 54 edges
10. `Draw` - 47 edges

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

## Communities (246 total, 165 thin omitted)

### Community 2 - ".fill_base"
Cohesion: 0.12
Nodes (6): paint_abyss(), paint_noise_gradient(), paint_plasma(), _paint_through(), pyramid_blur(), value_noise()

### Community 7 - "message"
Cohesion: 0.16
Nodes (4): _SaveLayoutAsDefault, SaveLayoutShapeAsDefault, SaveLayoutWeightsAsDefault, message()

### Community 8 - "describe.py"
Cohesion: 0.08
Nodes (25): dhcp_type(), dns_answers(), dns_question(), endpoints(), frame_kind(), handshake_message(), info(), is_dot11_control() (+17 more)

### Community 9 - "geometry.py"
Cohesion: 0.11
Nodes (8): canvas_fit(), padded_fit(), affine(), get_arc_points(), get_bearing(), rotate(), scale(), translate()

### Community 11 - "Buffer"
Cohesion: 0.07
Nodes (5): Buffer, StatusBuffer, TransactionManager, Notice, read()

### Community 12 - "Footer"
Cohesion: 0.07
Nodes (6): _FollowResize, Footer, on_off(), _Quiet, set_text(), tooltip()

### Community 13 - "FilterModal"
Cohesion: 0.10
Nodes (3): FilterModal, label_key(), value_key()

### Community 14 - "Panes"
Cohesion: 0.08
Nodes (4): _SashCorners, _SashLight, _PaneContainer, Panes

### Community 15 - "Dev/Host_API.py"
Cohesion: 0.22
Nodes (8): api_data(), dashboard(), _parse_packet(), receive_data(), send_command(), set_encryption(), set_target(), status()

### Community 16 - "MetaStatus"
Cohesion: 0.10
Nodes (4): MetaStatus, NoticeContent, _Swallowed, ToastCard

### Community 20 - "PacketBuffer"
Cohesion: 0.09
Nodes (3): _default_gateway_ip(), NetworkGraph, PacketBuffer

### Community 22 - "NewWorkspaceDialog"
Cohesion: 0.15
Nodes (3): DeleteWorkspaceDialog, NewWorkspaceDialog, RenameWorkspaceDialog

### Community 23 - "SessionRecorder"
Cohesion: 0.06
Nodes (12): link_of(), action(), decode(), dumps(), header(), mark(), packet(), packet_from_meta() (+4 more)

### Community 24 - "WorkspaceSorter"
Cohesion: 0.12
Nodes (4): WorkspaceSorter, delete(), create(), rename()

### Community 26 - "SettingsSection"
Cohesion: 0.09
Nodes (6): checked_value(), is_checked(), SettingsSection, save(), save(), on_change()

### Community 28 - "QWidget"
Cohesion: 0.11
Nodes (3): is_switch(), SettingCell, TopLayout

### Community 29 - "PacketColumnsModal"
Cohesion: 0.09
Nodes (8): RowZone, column_category(), column_position(), is_column_available(), PacketColumnsModal, autosave(), shown_columns(), tray_columns()

### Community 31 - "FindBar"
Cohesion: 0.09
Nodes (3): FindBar, walk(), FindField

### Community 37 - ".restyle"
Cohesion: 0.12
Nodes (3): _ComboLists, _StyledComboItems, StyleSignals

### Community 39 - "docking.py"
Cohesion: 0.16
Nodes (15): add_tab(), find(), is_split(), leaf(), leaf_of(), move_panel(), new_id(), normalize() (+7 more)

### Community 42 - "widgets/__init__.py"
Cohesion: 0.06
Nodes (20): conjugate(), quote(), delete_workspace(), drop_unused_labels(), make_workspace(), relist_workspace(), rename_workspace(), workspace_folder() (+12 more)

### Community 43 - "WifiForm"
Cohesion: 0.08
Nodes (4): set_enabled(), set_read_only(), set_text(), WifiForm

### Community 46 - "HVACChart"
Cohesion: 0.10
Nodes (4): DefenderHVACChart, follow_theme(), HVACChart, SniffedHVACChart

### Community 47 - "QWidget"
Cohesion: 0.08
Nodes (4): _LentPlaceholder, _SideStrip, _SideTitle, TabbedPane

### Community 50 - "CombinedTable"
Cohesion: 0.08
Nodes (5): VariableModal, autosave(), reset_all(), CombinedTable, entry()

### Community 53 - "packet_filter.py"
Cohesion: 0.14
Nodes (11): empty_state(), Field, FilterError, join_pair(), normal_value(), parse(), Parser, split_outside_quotes() (+3 more)

### Community 54 - "frame_callback"
Cohesion: 0.15
Nodes (9): _edge_distance(), display_name(), draw_arrow(), draw_chip(), draw_label(), frame_callback(), label_size(), place() (+1 more)

### Community 55 - "HostModal"
Cohesion: 0.15
Nodes (5): HostModal, autosave(), autosave(), reset_all(), shown()

### Community 58 - "Wifi"
Cohesion: 0.11
Nodes (6): _list_item(), Wifi, finish(), on_notification(), on_notification(), WLAN_CONNECTION_PARAMETERS

### Community 64 - "FadeIn"
Cohesion: 0.12
Nodes (6): DesktopFade, FadeIn, covered(), settle(), uncovered(), FadeOut

### Community 67 - ".leaf"
Cohesion: 0.13
Nodes (3): add(), click(), sync()

### Community 69 - "SlidersForm"
Cohesion: 0.12
Nodes (5): push_submarine_settings(), submarine_settings_synced(), ShiftWheelSlider, SlidersForm, slider_callback()

### Community 71 - "arpy2a.py"
Cohesion: 0.09
Nodes (3): Attack, PreAttack, toggle_IP_Forward

### Community 73 - "themes.py"
Cohesion: 0.13
Nodes (10): button_radius(), is_hex(), mode_info(), _old_palette(), read_gradient(), read_theme(), resolve_materials(), shade() (+2 more)

### Community 79 - "FlowLayout"
Cohesion: 0.05
Nodes (4): FlowLayout, WrapLayout, _Gaps, Builder

### Community 83 - "wifi_windows.py"
Cohesion: 0.12
Nodes (16): DOT11_SSID, GUID, _guid_bytes(), WLAN_ASSOCIATION_ATTRIBUTES, WLAN_AVAILABLE_NETWORK, WLAN_AVAILABLE_NETWORK_LIST, WLAN_CONNECTION_ATTRIBUTES, WLAN_CONNECTION_NOTIFICATION_DATA (+8 more)

### Community 91 - "Prod/Host_API.py"
Cohesion: 0.21
Nodes (7): api_data(), dashboard(), _parse_packet(), receive_data(), send_command(), set_encryption(), status()

### Community 94 - "pause_menu.py"
Cohesion: 0.07
Nodes (7): ButtonGroup, offered_sections(), GoBackToPreviousPage, GoForwardToNextPage, OpenPauseMenu, ToggleBookmark, ShowHelpMessage

### Community 99 - "palette_generator.py"
Cohesion: 0.24
Nodes (9): _at_lightness(), borders(), contrast(), generate(), _hex(), _hls(), inset(), lightness() (+1 more)

### Community 101 - "compile_filter"
Cohesion: 0.14
Nodes (9): compile_filter(), build(), between(), side(), end(), end_matches(), nickname(), is_broadcast() (+1 more)

### Community 105 - "ContextManager"
Cohesion: 0.06
Nodes (9): draw_vessel(), ContextManager, apply_scale_about(), _is_global(), _resolve_local_mac(), Canvas, DefenderWorldMap, House (+1 more)

### Community 107 - "router.py"
Cohesion: 0.10
Nodes (8): BoatMotion, Sprites, Triangle, WorkspacePage, NotFound, Page, TriangleCanvas, Map

### Community 112 - ".__init__"
Cohesion: 0.12
Nodes (5): from_tree(), split(), _Grip, _SashGrip, _ShadowWatch

### Community 114 - "SectionCard"
Cohesion: 0.11
Nodes (4): CategoryChip, checkbox(), SectionCard, WorkspaceChip

### Community 116 - "CheckboxOverlay"
Cohesion: 0.09
Nodes (7): PanelButton, CheckboxOverlay, ChooseShownDefenderFlagForms, ChooseShownDefenderModbusForms, ChooseShownModbusTableForms, ChooseShownNetworkActionForms, ChooseShownPacketConsoleColumns

### Community 121 - "ap_commands.py"
Cohesion: 0.12
Nodes (17): ap_tunnel_enabled(), ap_tunnel_key(), encryption_enabled(), encryption_key(), hvac_kalman_enabled(), _hvac_send(), kalman_enabled(), push_hvac_settings() (+9 more)

### Community 122 - ".fill"
Cohesion: 0.23
Nodes (9): page_tokens(), build_nav(), go(), on_filter(), refresh(), render(), shown(), start() (+1 more)

### Community 123 - "QWidget"
Cohesion: 0.13
Nodes (4): HideEffect, Layer, PageTransition, TransitionOverlay

### Community 124 - "_Dim"
Cohesion: 0.14
Nodes (3): _Dim, _Drawer, _FollowResize

### Community 132 - ".connect_to_saved_wifi"
Cohesion: 0.23
Nodes (4): finish(), on_activated(), on_state_changed(), on_timeout()

### Community 133 - "network_hosts/_builder.py"
Cohesion: 0.20
Nodes (3): NetworkDiagramCanvas, ToggleNetworkGraphRingView, Builder

### Community 136 - "Replay"
Cohesion: 0.08
Nodes (3): dissect(), RecordFilter, Replay

### Community 137 - "AnimationManager"
Cohesion: 0.07
Nodes (4): AnimationManager, CallbackRegistry, ClickManager, _GlobalClickFilter

### Community 142 - "scapy_all"
Cohesion: 0.07
Nodes (3): NetFilterQueueBaseClass, NetFilterQueue, NetFilterQueue

### Community 147 - "core/transforms.py"
Cohesion: 0.22
Nodes (5): padded_fit_uniform(), padded_fit_uniform_reverse(), shorten_line(), zoom_and_pan(), zoom_and_pan_reverse()

### Community 149 - "sys"
Cohesion: 0.15
Nodes (5): build_name(), main(), write_build_info(), BuildInfo, git()

### Community 151 - ".__init__"
Cohesion: 0.10
Nodes (8): status(), _escape(), kind_color(), clicked(), sheet(), open_notice(), session_stamp(), MarkdownModal

### Community 155 - "Wifi"
Cohesion: 0.11
Nodes (3): _in_nm_context(), Wifi, cached()

### Community 156 - ".strip_chart_layout"
Cohesion: 0.18
Nodes (6): choose_time_step(), decimals_for_step(), format_max_decimals(), format_tick(), nice_number(), nice_ticks()

### Community 159 - "paint_panel"
Cohesion: 0.07
Nodes (7): bar_inset(), minimized_thickness(), paint_mark(), _Peek, blurred_shape(), paint_panel(), surface_shadow()

### Community 160 - "MainWindow"
Cohesion: 0.07
Nodes (3): MainWindow, NativeFrame, WindowEdges

### Community 165 - "Visual"
Cohesion: 0.11
Nodes (3): draw_glow(), Visual, DenseMesh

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

### Community 187 - "Overlay"
Cohesion: 0.06
Nodes (10): SelectBackground, SelectColorTheme, EditModelStyle, EditStripChartStyle, EditWorkspaceAvailability, SelectRegisterPreset, SettingsOverlayButton, Overlay (+2 more)

### Community 189 - "ViewPort"
Cohesion: 0.13
Nodes (3): padded_fit_uniform(), zoom_and_pan(), ViewPort

### Community 190 - "ToggleButton"
Cohesion: 0.04
Nodes (7): ToggleButton, LinkToPage, OpenFavoritePage, PausePacketConsole, StreamIncomingPacketsToMcap, ToggleDebugLabels, ToggleFullscreen

### Community 192 - "frame_callback"
Cohesion: 0.67
Nodes (3): frame_callback(), sprite(), sprite_enabled()

### Community 193 - ".authored_weights"
Cohesion: 0.33
Nodes (3): valid(), walk(), walk()

### Community 196 - "Cyber-ICS Training Platform"
Cohesion: 0.22
Nodes (6): graphify, Cyber-ICS Training Platform, Intended use, Prebuilt Windows exe, Repository layout, The game lives in [`game/`](game/)

### Community 204 - "._scan_for_networks"
Cohesion: 0.36
Nodes (4): finish(), on_last_scan_changed(), on_scanned(), on_timeout()

### Community 209 - "Table"
Cohesion: 0.29
Nodes (4): Table, fill_order(), key(), spread_order()

### Community 213 - "frame_callback"
Cohesion: 0.67
Nodes (3): frame_callback(), sprite(), sprite_enabled()

### Community 214 - "os"
Cohesion: 0.14
Nodes (3): flush(), flush_all(), run()

### Community 224 - "menu_bar.py"
Cohesion: 0.06
Nodes (13): global_buttons(), bar_button_height(), CornerControls, draw_window_bar_line(), SquareButtons, _Strip, toggle_maximized(), window_bar_button_height() (+5 more)

### Community 226 - "pyside6_qtwidgets"
Cohesion: 0.06
Nodes (23): form_order(), Scrollable, BaseForm, FlagsForm, HVACFlagsForm, SubmarineFlagsForm, HVACKalmanToggleForm, SubmarineKalmanToggleForm (+15 more)

### Community 229 - "important_buttons/__init__.py"
Cohesion: 0.02
Nodes (38): AbortAllNetworkActions, ImportantButton, open_in_browser(), ClearAllCapturedBufferData, ClearModbusAndModelData, ClearNetworkHosts, ClearPacketConsole, ClearSavedWorkspaceInputs (+30 more)

### Community 234 - "modbus_function"
Cohesion: 0.50
Nodes (4): modbus_function(), modbus_info(), modbus_summary(), register_values()

### Community 235 - "Report"
Cohesion: 0.09
Nodes (4): Report, NMapper, InterfaceManager, job()

## Knowledge Gaps
- **165 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ContextManager` connect `ContextManager` to `ProcessManager`, `network_hosts/_builder.py`, `AnimationManager`, `ShiftWheel`, `Paths`, `docking.py`, `LocalizationManager`, `widgets/__init__.py`, `Style`, `Preferences`, `PageManager`, `Performance`, `Overlay`, `KeyBinds`, `Router`, `InputManager`, `.discover`, `.reload_preferences`, `buffer_manager.py`, `pause_menu.py`, `Toasts`, `menu_bar.py`, `pyside6_qtwidgets`, `important_buttons/__init__.py`, `router.py`, `Json`, `CheckboxOverlay`, `SmoothWheel`?**
  _High betweenness centrality (0.253) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `ContextManager` (e.g. with `AnimationManager` and `ClickManager`) actually correct?**
  _`ContextManager` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `.__init__` be split into smaller, more focused modules?**
  _Cohesion score 0.13157894736842105 - nodes in this community are weakly interconnected._
- **Why does `Style` connect `Style` to `menu_bar.py`, `.lift_button`, `.brush`, `.material`, `.restyle`, `.theme_family`, `important_buttons/__init__.py`, `ContextManager`, `.save_theme`, `._build_stylesheet`, `_DressedWidgets`, `ShiftWheel`, `SettingsSection`, `Overlay`?**
  _High betweenness centrality (0.085) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Style` (e.g. with `ContextManager` and `SettingsSection`) actually correct?**
  _`Style` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `.fill_base` be split into smaller, more focused modules?**
  _Cohesion score 0.11666666666666667 - nodes in this community are weakly interconnected._
- **Why does `ConfigEditor` connect `ConfigEditor` to `.collect`, `NoteBrowser`, `Rows`, `.leaf`, `.build_description_tab`, `important_buttons/__init__.py`, `.add_setting_row`, `widgets/__init__.py`, `router.py`, `WorkspaceSelectPage`, `LayoutEditor`, `.build_tabs`, `WorkspaceSorter`, `QWidget`, `FindBar`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._