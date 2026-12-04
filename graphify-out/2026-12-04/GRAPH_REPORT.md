# Graph Report - cybersecurity-game  (2026-12-04)

## Corpus Check
- 334 files · ~279,877 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 32 file(s) not represented in the graph (top: .ino 8, .pcap 5, .pcapng 4)

## Summary
- 4992 nodes · 10467 edges · 239 communities (87 shown, 152 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 492 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `91355771`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Canvas
- Paths
- background.py
- MetaPacket
- PreferencesData
- modal.py
- describe.py
- network_diagram.py
- _base_button.py
- Buffer
- Footer
- FilterModal
- Panes
- Dev/Host_API.py
- MetaStatus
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
- .add_setting_row
- PacketColumnsModal
- AttackHMI_relay_ramp_attack.py
- FindBar
- AnimationManager
- record_schema.py
- ._build_stylesheet
- Draw
- .apply_theme
- ConfigEditor
- docking.py
- LocalizationManager
- config_editor.py
- WifiForm
- Style
- WifiBaseClass
- modbus_model/_builder.py
- QWidget
- SettingsPage
- LayoutEditor
- CombinedTable
- _DressedWidgets
- Preferences
- filter_overlay.py
- frame_callback
- HostModal
- Performance
- Wifi
- TabStrip
- Modify
- KeyBinds
- Router
- ListZone
- Rows
- .leaf
- Meter
- SlidersForm
- InputManager
- Attack
- CycleBox
- style.py
- Camera
- DefenderModbusBuffer
- Constellation
- PageManager
- FlowLayout
- launch.py
- DragHandle
- wifi_windows.py
- VariableModal
- PrivilegedHelper
- VisualPalette
- .refresh_usage
- server.py
- Draw
- _Chip
- ChoiceList
- PauseMenu
- ToggleBookmark
- Toasts
- Camera
- _Swallowed
- VectorField
- palette_generator.py
- DragPayload
- compile_filter
- .collapsed
- StatusBell
- pyside6_qtwidgets
- NoteBrowser
- Map
- Json
- ._draw_text
- ComboColumn
- .fixed_width_wrapper
- .__init__
- .record_poll
- SectionCard
- ArpSpoofer
- CheckboxOverlay
- SmoothWheel
- dumps
- StripChartBase
- ap_commands.py
- .fill
- .show
- _Dim
- leaf_of
- PopupEntrance
- host.py
- .collect
- WindowEdges
- _DropPreview
- .new_tab
- Report
- Builder
- edit_workspace_availability.py
- RecordFilter
- CallbackRegistry
- GrowingButton
- WorkspaceSelectPage
- MitmTable
- NetFilterQueue
- PopupWindow
- MaterialEditorPopup
- ConfigureThisWorkspace
- GoForwardToNextPage
- LinkToPage
- APPoller
- json
- Scrollable
- .__init__
- ShiftWheel
- ModeForm
- Wifi
- .strip_chart_layout
- bare_icon
- select_background.py
- paint_panel
- MainWindow
- WindowControls
- Master
- Slave
- Visual
- Visualizer.py
- .record_action
- IP Forwarding
- WindowBarButton
- _MapCanvas
- Panel
- TextArea
- LoadMcapIntoPacketBuffer
- OpenSettingsPage
- Install NMap
- SaveToastPositionAsDefault
- saved/__init__.py
- NMap Scan Failed
- Wi-Fi Control Unavailable
- .save_current_page
- .prepare_page_config
- _Drawer
- ButtonModal
- DropZone
- router.py
- ToggleButton
- frame_callback
- .authored_weights
- DenseMesh
- Can't Reach the Access Point
- Cyber-ICS Training Platform
- Host Not Found
- ARP Spoof Error
- .__init__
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
- threading
- Wi-Fi Connection Failed
- Overlay
- Network Not Found
- No Saved Connection
- .build_menu_bar_section
- Wi-Fi Is Off
- WinDivert Couldn't Open
- WindowDrag
- ContextManager
- .__init__
- important_buttons/__init__.py
- SelectRegisterPreset
- NMapper
- .setText
- modbus_panel/_builder.py
- MenuBar
- .arrow

## God Nodes (most connected - your core abstractions)
1. `ContextManager` - 146 edges
2. `Style` - 114 edges
3. `ImportantButton` - 114 edges
4. `Overlay` - 82 edges
5. `MetaPacket` - 63 edges
6. `ConfigEditor` - 62 edges
7. `MenuBar` - 62 edges
8. `BaseForm` - 62 edges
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

## Communities (239 total, 152 thin omitted)

### Community 0 - "Canvas"
Cohesion: 0.08
Nodes (4): Canvas, DefenderWorldMap, House, WorldMap

### Community 1 - "Paths"
Cohesion: 0.12
Nodes (3): _dialog_parent(), file_dialog(), Paths

### Community 2 - "background.py"
Cohesion: 0.13
Nodes (6): paint_abyss(), paint_noise_gradient(), paint_plasma(), _paint_through(), pyramid_blur(), value_noise()

### Community 3 - "MetaPacket"
Cohesion: 0.03
Nodes (12): DefenderMapBuffer, HouseBuffer, Channel, ModbusBuffer, NetworkGraph, StatusBuffer, MapBuffer, Transaction (+4 more)

### Community 7 - "modal.py"
Cohesion: 0.05
Nodes (12): DeleteAllUserData, DeleteAllWorkspaceSavedData, SavePacketColumnsAsDefault, ask_to_quit(), QuitApplication, ResetCurrentPageToDefaults, _SaveLayoutAsDefault, SaveLayoutShapeAsDefault (+4 more)

### Community 8 - "describe.py"
Cohesion: 0.07
Nodes (29): dhcp_type(), dns_answers(), dns_question(), endpoints(), frame_kind(), handshake_message(), info(), is_dot11_control() (+21 more)

### Community 9 - "network_diagram.py"
Cohesion: 0.13
Nodes (5): apply_scale_about(), scale(), translate(), NetworkDiagramCanvas, Builder

### Community 10 - "_base_button.py"
Cohesion: 0.14
Nodes (5): open_in_browser(), ImportThemes, OpenAccessPointConfigInBrowser, OpenProjectRepository, ReportAnIssue

### Community 11 - "Buffer"
Cohesion: 0.06
Nodes (4): Buffer, dissect(), Notice, Replay

### Community 12 - "Footer"
Cohesion: 0.06
Nodes (8): BuildInfo, _FollowResize, Footer, on_off(), on_off(), _Quiet, set_text(), tooltip()

### Community 13 - "FilterModal"
Cohesion: 0.08
Nodes (3): FilterModal, label_key(), value_key()

### Community 14 - "Panes"
Cohesion: 0.11
Nodes (3): _SashCorners, _SashLight, Panes

### Community 15 - "Dev/Host_API.py"
Cohesion: 0.11
Nodes (16): api_data(), dashboard(), _parse_packet(), receive_data(), send_command(), set_encryption(), set_target(), status() (+8 more)

### Community 16 - "MetaStatus"
Cohesion: 0.18
Nodes (3): MetaStatus, NoticeContent, ToastCard

### Community 22 - "NewWorkspaceDialog"
Cohesion: 0.15
Nodes (3): DeleteWorkspaceDialog, NewWorkspaceDialog, RenameWorkspaceDialog

### Community 24 - "WorkspaceSorter"
Cohesion: 0.09
Nodes (4): WorkspaceSorter, delete(), create(), rename()

### Community 26 - "SettingsSection"
Cohesion: 0.10
Nodes (5): checked_value(), SettingsSection, save(), save(), on_change()

### Community 27 - "DefenderStatusBuffer"
Cohesion: 0.09
Nodes (3): APCommand, DefenderStatusBuffer, _PollUnpacker

### Community 29 - "PacketColumnsModal"
Cohesion: 0.09
Nodes (9): RowZone, ChooseShownPacketConsoleColumns, column_category(), column_position(), is_column_available(), PacketColumnsModal, autosave(), shown_columns() (+1 more)

### Community 31 - "FindBar"
Cohesion: 0.09
Nodes (3): FindBar, walk(), FindField

### Community 33 - "record_schema.py"
Cohesion: 0.25
Nodes (4): link_of(), packet(), packet_from_meta(), raw_bytes()

### Community 35 - "._build_stylesheet"
Cohesion: 0.08
Nodes (3): at_opacity(), shaded(), face()

### Community 39 - "docking.py"
Cohesion: 0.13
Nodes (14): add_tab(), find(), is_split(), leaf(), move_panel(), new_id(), normalize(), tidy() (+6 more)

### Community 42 - "config_editor.py"
Cohesion: 0.18
Nodes (10): delete_workspace(), drop_unused_labels(), make_workspace(), relist_workspace(), rename_workspace(), workspace_folder(), workspace_labels(), workspace_name_problems() (+2 more)

### Community 43 - "WifiForm"
Cohesion: 0.08
Nodes (4): set_enabled(), set_read_only(), set_text(), WifiForm

### Community 46 - "modbus_model/_builder.py"
Cohesion: 0.09
Nodes (4): DefenderHVACChart, follow_theme(), HVACChart, SniffedHVACChart

### Community 47 - "QWidget"
Cohesion: 0.06
Nodes (8): bar_inset(), _LentPlaceholder, minimized_thickness(), paint_mark(), PeekArrow, _SideStrip, _SideTitle, TabbedPane

### Community 48 - "SettingsPage"
Cohesion: 0.05
Nodes (4): SettingsPage, save(), on_change(), SettingsSection

### Community 53 - "filter_overlay.py"
Cohesion: 0.12
Nodes (13): conjugate(), empty_state(), Field, FilterError, join_pair(), normal_value(), parse(), Parser (+5 more)

### Community 54 - "frame_callback"
Cohesion: 0.15
Nodes (9): _edge_distance(), display_name(), draw_arrow(), draw_chip(), draw_label(), frame_callback(), label_size(), place() (+1 more)

### Community 55 - "HostModal"
Cohesion: 0.16
Nodes (5): HostModal, autosave(), autosave(), reset_all(), shown()

### Community 58 - "Wifi"
Cohesion: 0.11
Nodes (5): _list_item(), Wifi, finish(), on_notification(), on_notification()

### Community 64 - "Router"
Cohesion: 0.06
Nodes (10): App, Router, DesktopFade, FadeIn, covered(), settle(), uncovered(), FadeOut (+2 more)

### Community 67 - ".leaf"
Cohesion: 0.13
Nodes (4): read_note(), refresh_preview(), add(), is_switch()

### Community 69 - "SlidersForm"
Cohesion: 0.09
Nodes (8): push_hvac_settings(), push_submarine_settings(), submarine_settings_synced(), ShiftWheelSlider, HVACSlidersForm, SlidersForm, slider_callback(), SubmarineSlidersForm

### Community 71 - "Attack"
Cohesion: 0.18
Nodes (3): Attack, PreAttack, toggle_IP_Forward

### Community 73 - "style.py"
Cohesion: 0.11
Nodes (12): button_radius(), gradient_points(), is_hex(), mode_info(), _old_palette(), read_gradient(), read_theme(), resolve_materials() (+4 more)

### Community 81 - "launch.py"
Cohesion: 0.18
Nodes (7): HelperHandle, _PopenHandle, spawn(), _spawn_linux(), _spawn_mac(), _spawn_windows(), _WindowsHandle

### Community 83 - "wifi_windows.py"
Cohesion: 0.12
Nodes (17): DOT11_SSID, GUID, _guid_bytes(), WLAN_ASSOCIATION_ATTRIBUTES, WLAN_AVAILABLE_NETWORK, WLAN_AVAILABLE_NETWORK_LIST, WLAN_CONNECTION_ATTRIBUTES, WLAN_CONNECTION_NOTIFICATION_DATA (+9 more)

### Community 84 - "VariableModal"
Cohesion: 0.20
Nodes (3): VariableModal, autosave(), reset_all()

### Community 88 - "server.py"
Cohesion: 0.08
Nodes (11): Sniffer, build_capability(), _Echo, _BufferShim, _ContextStub, _dispatch(), run(), flusher() (+3 more)

### Community 96 - "Camera"
Cohesion: 0.11
Nodes (5): Camera, padded_fit_uniform(), padded_fit_uniform_reverse(), zoom_and_pan(), zoom_and_pan_reverse()

### Community 99 - "palette_generator.py"
Cohesion: 0.24
Nodes (9): _at_lightness(), borders(), contrast(), generate(), _hex(), _hls(), inset(), lightness() (+1 more)

### Community 101 - "compile_filter"
Cohesion: 0.14
Nodes (9): compile_filter(), build(), between(), side(), end(), end_matches(), nickname(), is_broadcast() (+1 more)

### Community 105 - "pyside6_qtwidgets"
Cohesion: 0.07
Nodes (11): get_arc_points(), get_bearing(), rotate(), ButtonGroup, offered_sections(), global_buttons(), bar_button_height(), toggle_maximized() (+3 more)

### Community 106 - "NoteBrowser"
Cohesion: 0.05
Nodes (4): NoteBrowser, NoteCache, SummaryDrawer, update()

### Community 112 - ".__init__"
Cohesion: 0.12
Nodes (5): from_tree(), split(), _Grip, _SashGrip, _ShadowWatch

### Community 114 - "SectionCard"
Cohesion: 0.14
Nodes (3): CategoryChip, checkbox(), SectionCard

### Community 116 - "CheckboxOverlay"
Cohesion: 0.08
Nodes (11): PanelButton, CheckboxOverlay, ChooseShownDefenderFlagForms, ChooseShownDefenderModbusForms, ChooseShownModbusTableForms, ChooseShownNetworkActionForms, FlagsForm, HVACFlagsForm (+3 more)

### Community 121 - "ap_commands.py"
Cohesion: 0.11
Nodes (17): ap_tunnel_enabled(), ap_tunnel_key(), encryption_enabled(), hvac_kalman_enabled(), _hvac_send(), kalman_enabled(), read_hvac_state(), set_ap_tunnel() (+9 more)

### Community 122 - ".fill"
Cohesion: 0.23
Nodes (9): page_tokens(), build_nav(), go(), on_filter(), refresh(), render(), shown(), start() (+1 more)

### Community 123 - ".show"
Cohesion: 0.06
Nodes (5): HideEffect, Layer, PageTransition, TransitionOverlay, Scanlines

### Community 124 - "_Dim"
Cohesion: 0.15
Nodes (3): _Dim, _FollowResize, _OnHide

### Community 128 - ".collect"
Cohesion: 0.15
Nodes (3): read(), remove_nested(), set_nested()

### Community 136 - "RecordFilter"
Cohesion: 0.15
Nodes (3): decode(), header(), RecordFilter

### Community 137 - "CallbackRegistry"
Cohesion: 0.14
Nodes (3): CallbackRegistry, ClickManager, _GlobalClickFilter

### Community 138 - "GrowingButton"
Cohesion: 0.09
Nodes (3): TitleFooter, GrowingButton, TitleMenu

### Community 139 - "WorkspaceSelectPage"
Cohesion: 0.09
Nodes (3): fade_in(), WorkspaceButton, WorkspaceSelectPage

### Community 142 - "NetFilterQueue"
Cohesion: 0.09
Nodes (3): NetFilterQueueBaseClass, NetFilterQueue, NetFilterQueue

### Community 143 - "PopupWindow"
Cohesion: 0.08
Nodes (3): ModalWindow, PopupWindow, Scrim

### Community 144 - "MaterialEditorPopup"
Cohesion: 0.10
Nodes (3): MaterialEditor, preview(), MaterialEditorPopup

### Community 149 - "json"
Cohesion: 0.17
Nodes (4): build_name(), main(), write_build_info(), git()

### Community 150 - "Scrollable"
Cohesion: 0.04
Nodes (10): StripChart, form_order(), _Gaps, Scrollable, Builder, Builder, Builder, Builder (+2 more)

### Community 151 - ".__init__"
Cohesion: 0.11
Nodes (6): status(), kind_color(), clicked(), sheet(), open_notice(), session_stamp()

### Community 155 - "Wifi"
Cohesion: 0.08
Nodes (7): _in_nm_context(), Wifi, finish(), on_activated(), on_state_changed(), on_timeout(), cached()

### Community 156 - ".strip_chart_layout"
Cohesion: 0.18
Nodes (6): choose_time_step(), decimals_for_step(), format_max_decimals(), format_tick(), nice_number(), nice_ticks()

### Community 169 - "IP Forwarding"
Cohesion: 0.40
Nodes (4): IP Forwarding, Linux, macOS / other systems, Windows

### Community 172 - "Panel"
Cohesion: 0.07
Nodes (5): panel(), blurred_shape(), _DrawerLayout, Panel, surface_shadow()

### Community 173 - "TextArea"
Cohesion: 0.10
Nodes (4): TextArea, Builder, is_on(), Builder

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
Cohesion: 0.12
Nodes (7): SelectColorTheme, EditModelStyle, EditStripChartStyle, is_checked(), SettingsOverlayButton, ButtonModal, MarkdownModal

### Community 189 - "router.py"
Cohesion: 0.04
Nodes (15): random_spline_path(), canvas_fit(), padded_fit(), padded_fit_uniform(), zoom_and_pan(), ViewPort, affine(), BoatMotion (+7 more)

### Community 190 - "ToggleButton"
Cohesion: 0.05
Nodes (7): ToggleButton, PausePacketConsole, StreamIncomingPacketsToMcap, ToggleFullscreen, ToggleLightDarkMode, ToggleNetworkGraphRingView, ToggleStripChartAutoFit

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

### Community 214 - "threading"
Cohesion: 0.06
Nodes (4): flush(), flush_all(), run(), _is_global()

### Community 224 - "WindowDrag"
Cohesion: 0.12
Nodes (4): draw_window_bar_line(), SquareButtons, _Strip, WindowDrag

### Community 226 - "ContextManager"
Cohesion: 0.06
Nodes (13): ContextManager, ProcessManager, Process, BaseForm, APConnectForm, APTunnelForm, ArpForm, DosForm (+5 more)

### Community 229 - "important_buttons/__init__.py"
Cohesion: 0.04
Nodes (25): AbortAllNetworkActions, ImportantButton, ClearAllCapturedBufferData, ClearModbusAndModelData, ClearNetworkHosts, ClearPacketConsole, ClearSavedWorkspaceInputs, EditModbusRegisterDisplay (+17 more)

### Community 235 - "NMapper"
Cohesion: 0.14
Nodes (3): NMapper, InterfaceManager, job()

### Community 248 - "modbus_panel/_builder.py"
Cohesion: 0.31
Nodes (3): align_decimals(), format_number(), fraction_width()

## Knowledge Gaps
- **152 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ContextManager` connect `ContextManager` to `Paths`, `background.py`, `MetaPacket`, `.reset_page`, `modal.py`, `CallbackRegistry`, `network_diagram.py`, `Buffer`, `Footer`, `_base_button.py`, `ConfigureThisWorkspace`, `GoForwardToNextPage`, `LinkToPage`, `Scrollable`, `ShiftWheel`, `PacketColumnsModal`, `AnimationManager`, `.apply_theme`, `docking.py`, `LocalizationManager`, `config_editor.py`, `Style`, `modbus_model/_builder.py`, `Preferences`, `filter_overlay.py`, `Performance`, `ButtonModal`, `KeyBinds`, `router.py`, `Router`, `SlidersForm`, `InputManager`, `style.py`, `.start_build`, `PageManager`, `PrivilegedHelper`, `threading`, `Toasts`, `important_buttons/__init__.py`, `pyside6_qtwidgets`, `Json`, `.setText`, `CheckboxOverlay`, `SmoothWheel`, `modbus_panel/_builder.py`, `host.py`?**
  _High betweenness centrality (0.265) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `ContextManager` (e.g. with `AnimationManager` and `ClickManager`) actually correct?**
  _`ContextManager` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `Canvas` be split into smaller, more focused modules?**
  _Cohesion score 0.0761904761904762 - nodes in this community are weakly interconnected._
- **Why does `Style` connect `Style` to `ContextManager`, `._build_stylesheet`, `.brush`, `.apply_theme`, `.theme_family`, `style.py`, `.save_theme`, `_base_button.py`, `pyside6_qtwidgets`, `.setText`, `.setting`, `_DressedWidgets`, `Overlay`, `SettingsSection`, `ButtonModal`, `.load_imported_themes`?**
  _High betweenness centrality (0.097) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Style` (e.g. with `ContextManager` and `SettingsSection`) actually correct?**
  _`Style` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `Paths` be split into smaller, more focused modules?**
  _Cohesion score 0.11688311688311688 - nodes in this community are weakly interconnected._
- **Why does `ConfigEditor` connect `ConfigEditor` to `.collect`, `Rows`, `.leaf`, `.new_tab`, `.section`, `pyside6_qtwidgets`, `config_editor.py`, `NoteBrowser`, `WorkspaceSelectPage`, `LayoutEditor`, `ConfigureThisWorkspace`, `.refresh_usage`, `WorkspaceSorter`, `.build_menu_bar_section`, `.add_setting_row`, `router.py`, `FindBar`?**
  _High betweenness centrality (0.071) - this node is a cross-community bridge._