# Graph Report - cybersecurity-game  (2026-12-04)

## Corpus Check
- 313 files · ~271,784 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 32 file(s) not represented in the graph (top: .ino 8, .pcap 5, .pcapng 4)

## Summary
- 4787 nodes · 9995 edges · 235 communities (81 shown, 154 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 465 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `9fa5ee5f`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- .__init__
- FileStream
- .fill_base
- MetaPacket
- PreferencesData
- ProcessManager
- save_layout_as_default.py
- describe.py
- math
- Report
- VariableModal
- Footer
- FilterModal
- Panes
- Dev/Host_API.py
- ToastCard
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
- .new_tab
- PacketColumnsModal
- AttackHMI_relay_ramp_attack.py
- FindBar
- App
- .material
- Draw
- ChoiceList
- ConfigEditor
- docking.py
- LocalizationManager
- .save_theme
- config_editor.py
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
- FilterError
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
- _Indicator
- Rows
- .leaf
- Meter
- SlidersForm
- InputManager
- Attack
- CycleBox
- themes.py
- Camera
- buffer_manager.py
- Constellation
- FlowLayout
- DragHandle
- wifi_windows.py
- packet_filter.py
- VisualPalette
- .build_tabs
- Process
- Draw
- _Chip
- Prod/Host_API.py
- PauseMenu
- .__init__
- ToggleBookmark
- Toasts
- Camera
- NoteBrowser
- VectorField
- palette_generator.py
- MaterialEditorPopup
- compile_filter
- .field_options
- StatusBell
- ContextManager
- SummaryDrawer
- WrapLayout
- Json
- ._draw_line
- ComboColumn
- .fixed_width_wrapper
- _Grip
- .add_setting_row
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
- Overlay
- .__init__
- Denier
- QRect
- developer_text
- DragPayload
- Builder
- confirm_dialog
- Replay
- AnimationManager
- GrowingButton
- WorkspaceSelectPage
- MitmTable
- NetFilterQueue
- PopupWindow
- MaterialEditor
- NoteCache
- .build_summary
- .arrow
- .__init__
- combined.py
- widgets/__init__.py
- .__init__
- ShiftWheel
- .__init__
- APPoller
- Wifi
- .strip_chart_layout
- .render_blurred
- paint_panel
- MainWindow
- TitleMenu
- Master
- Slave
- .build_menu_bar_section
- Visual
- SettingsSection
- IP Forwarding
- quit_application.py
- .__init__
- Builder
- .integer
- Install NMap
- SelectRegisterPreset
- SelectBackground
- NMap Scan Failed
- Wi-Fi Control Unavailable
- ModeForm
- .save_current_page
- PageManager
- .prepare_page_config
- .play
- ButtonModal
- DropZone
- HideEffect
- ToggleButton
- .authored_weights
- Can't Reach the Access Point
- Cyber-ICS Training Platform
- Host Not Found
- ARP Spoof Error
- _Drawer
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
- os
- Wi-Fi Connection Failed
- ModalWindow
- Network Not Found
- No Saved Connection
- Scrim
- DenseMesh
- Wi-Fi Is Off
- WinDivert Couldn't Open
- menu_bar.py
- BaseForm
- .build_description_tab
- important_buttons/__init__.py
- NMapper
- fade_in
- MenuBar

## God Nodes (most connected - your core abstractions)
1. `ContextManager` - 140 edges
2. `ImportantButton` - 110 edges
3. `Style` - 106 edges
4. `Overlay` - 82 edges
5. `ConfigEditor` - 62 edges
6. `BaseForm` - 62 edges
7. `MetaPacket` - 57 edges
8. `MenuBar` - 56 edges
9. `DockArea` - 54 edges
10. `Draw` - 46 edges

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

## Communities (235 total, 154 thin omitted)

### Community 0 - ".__init__"
Cohesion: 0.11
Nodes (6): frame_callback(), sprite(), sprite_enabled(), frame_callback(), sprite(), sprite_enabled()

### Community 1 - "FileStream"
Cohesion: 0.12
Nodes (3): _dialog_parent(), file_dialog(), FileStream

### Community 2 - ".fill_base"
Cohesion: 0.21
Nodes (5): paint_abyss(), paint_noise_gradient(), paint_plasma(), _paint_through(), value_noise()

### Community 3 - "MetaPacket"
Cohesion: 0.07
Nodes (4): Channel, Transaction, TransactionManager, MetaPacket

### Community 7 - "save_layout_as_default.py"
Cohesion: 0.13
Nodes (5): _SaveLayoutAsDefault, SaveLayoutShapeAsDefault, SaveLayoutWeightsAsDefault, ShowHelpMessage, message()

### Community 8 - "describe.py"
Cohesion: 0.07
Nodes (29): dhcp_type(), dns_answers(), dns_question(), endpoints(), frame_kind(), handshake_message(), info(), is_dot11_control() (+21 more)

### Community 9 - "math"
Cohesion: 0.06
Nodes (13): draw_vessel(), apply_scale_about(), get_arc_points(), get_bearing(), rotate(), scale(), translate(), Canvas (+5 more)

### Community 11 - "VariableModal"
Cohesion: 0.20
Nodes (3): VariableModal, autosave(), reset_all()

### Community 12 - "Footer"
Cohesion: 0.06
Nodes (8): BuildInfo, git(), _FollowResize, Footer, on_off(), _Quiet, set_text(), tooltip()

### Community 14 - "Panes"
Cohesion: 0.10
Nodes (3): _SashCorners, _SashLight, Panes

### Community 15 - "Dev/Host_API.py"
Cohesion: 0.22
Nodes (8): api_data(), dashboard(), _parse_packet(), receive_data(), send_command(), set_encryption(), set_target(), status()

### Community 16 - "ToastCard"
Cohesion: 0.14
Nodes (3): NoticeContent, _Swallowed, ToastCard

### Community 20 - "PacketBuffer"
Cohesion: 0.08
Nodes (3): _default_gateway_ip(), NetworkGraph, PacketBuffer

### Community 22 - "NewWorkspaceDialog"
Cohesion: 0.13
Nodes (3): DeleteWorkspaceDialog, NewWorkspaceDialog, RenameWorkspaceDialog

### Community 23 - "SessionRecorder"
Cohesion: 0.05
Nodes (13): link_of(), action(), decode(), dumps(), header(), mark(), packet(), packet_from_meta() (+5 more)

### Community 24 - "WorkspaceSorter"
Cohesion: 0.10
Nodes (4): WorkspaceSorter, delete(), create(), rename()

### Community 26 - "SettingsSection"
Cohesion: 0.10
Nodes (6): checked_value(), is_checked(), SettingsSection, save(), save(), on_change()

### Community 27 - "DefenderStatusBuffer"
Cohesion: 0.09
Nodes (3): APCommand, DefenderStatusBuffer, _PollUnpacker

### Community 29 - "PacketColumnsModal"
Cohesion: 0.09
Nodes (8): RowZone, column_category(), column_position(), is_column_available(), PacketColumnsModal, autosave(), shown_columns(), tray_columns()

### Community 31 - "FindBar"
Cohesion: 0.09
Nodes (3): FindBar, walk(), FindField

### Community 38 - "ConfigEditor"
Cohesion: 0.11
Nodes (4): ConfigEditor, walk(), remove_nested(), set_nested()

### Community 39 - "docking.py"
Cohesion: 0.12
Nodes (17): add_tab(), find(), from_tree(), split(), is_split(), leaf(), leaf_of(), move_panel() (+9 more)

### Community 42 - "config_editor.py"
Cohesion: 0.08
Nodes (15): conjugate(), quote(), delete_workspace(), drop_unused_labels(), make_workspace(), relist_workspace(), rename_workspace(), workspace_folder() (+7 more)

### Community 43 - "WifiForm"
Cohesion: 0.11
Nodes (4): set_enabled(), set_read_only(), set_text(), WifiForm

### Community 46 - "HVACChart"
Cohesion: 0.11
Nodes (3): DefenderHVACChart, HVACChart, SniffedHVACChart

### Community 47 - "QWidget"
Cohesion: 0.11
Nodes (3): _LentPlaceholder, _SideStrip, TabbedPane

### Community 51 - "_DressedWidgets"
Cohesion: 0.11
Nodes (3): _DressedWidgets, _StyledComboItems, StyleSignals

### Community 53 - "FilterError"
Cohesion: 0.26
Nodes (4): FilterError, parse(), Parser, tokenize()

### Community 54 - "frame_callback"
Cohesion: 0.15
Nodes (9): _edge_distance(), display_name(), draw_arrow(), draw_chip(), draw_label(), frame_callback(), label_size(), place() (+1 more)

### Community 55 - "HostModal"
Cohesion: 0.15
Nodes (5): HostModal, autosave(), autosave(), reset_all(), shown()

### Community 59 - "TabStrip"
Cohesion: 0.09
Nodes (4): paint_mark(), PeekArrow, _SideTitle, TabStrip

### Community 63 - "ModbusBuffer"
Cohesion: 0.06
Nodes (3): HouseBuffer, ModbusBuffer, MapBuffer

### Community 64 - "FadeIn"
Cohesion: 0.14
Nodes (3): DesktopFade, FadeIn, FadeOut

### Community 69 - "SlidersForm"
Cohesion: 0.13
Nodes (4): push_submarine_settings(), ShiftWheelSlider, SlidersForm, slider_callback()

### Community 71 - "Attack"
Cohesion: 0.18
Nodes (3): Attack, PreAttack, toggle_IP_Forward

### Community 73 - "themes.py"
Cohesion: 0.15
Nodes (9): button_radius(), is_hex(), _old_palette(), read_gradient(), read_theme(), resolve_materials(), shade(), style_setting() (+1 more)

### Community 75 - "buffer_manager.py"
Cohesion: 0.04
Nodes (6): DefenderMapBuffer, DefenderModbusBuffer, StatusBuffer, MetaStatus, Notice, read()

### Community 83 - "wifi_windows.py"
Cohesion: 0.09
Nodes (20): DOT11_SSID, GUID, _guid_bytes(), _list_item(), finish(), on_notification(), WLAN_ASSOCIATION_ATTRIBUTES, WLAN_AVAILABLE_NETWORK (+12 more)

### Community 84 - "packet_filter.py"
Cohesion: 0.21
Nodes (7): empty_state(), Field, join_pair(), normal_value(), split_outside_quotes(), to_state(), unquote()

### Community 88 - "Process"
Cohesion: 0.07
Nodes (5): Buffer, _is_global(), _resolve_local_mac(), NetFilterQueueBaseClass, Process

### Community 91 - "Prod/Host_API.py"
Cohesion: 0.21
Nodes (7): api_data(), dashboard(), _parse_packet(), receive_data(), send_command(), set_encryption(), status()

### Community 94 - "ToggleBookmark"
Cohesion: 0.12
Nodes (3): GoBackToPreviousPage, GoForwardToNextPage, ToggleBookmark

### Community 96 - "Camera"
Cohesion: 0.10
Nodes (6): affine(), Camera, padded_fit_uniform(), padded_fit_uniform_reverse(), zoom_and_pan(), zoom_and_pan_reverse()

### Community 99 - "palette_generator.py"
Cohesion: 0.24
Nodes (9): _at_lightness(), borders(), contrast(), generate(), _hex(), _hls(), inset(), lightness() (+1 more)

### Community 101 - "compile_filter"
Cohesion: 0.14
Nodes (9): compile_filter(), build(), between(), side(), end(), end_matches(), nickname(), is_broadcast() (+1 more)

### Community 103 - "StatusBell"
Cohesion: 0.14
Nodes (3): open_notice(), StatusBell, MarkdownModal

### Community 112 - "_Grip"
Cohesion: 0.15
Nodes (3): _Grip, _SashGrip, _ShadowWatch

### Community 114 - "SectionCard"
Cohesion: 0.14
Nodes (3): CategoryChip, checkbox(), SectionCard

### Community 116 - "CheckboxOverlay"
Cohesion: 0.07
Nodes (9): ListZone, CheckboxOverlay, form_order(), ChooseShownDefenderFlagForms, ChooseShownDefenderModbusForms, ChooseShownNetworkActionForms, Builder, HVACSlidersForm (+1 more)

### Community 121 - "ap_commands.py"
Cohesion: 0.12
Nodes (18): ap_tunnel_enabled(), ap_tunnel_key(), encryption_enabled(), encryption_key(), hvac_kalman_enabled(), _hvac_send(), kalman_enabled(), push_hvac_settings() (+10 more)

### Community 122 - ".fill"
Cohesion: 0.23
Nodes (9): page_tokens(), build_nav(), go(), on_filter(), refresh(), render(), shown(), start() (+1 more)

### Community 123 - "QWidget"
Cohesion: 0.17
Nodes (3): Layer, PageTransition, TransitionOverlay

### Community 124 - "_Dim"
Cohesion: 0.15
Nodes (3): _Dim, _FollowResize, _OnHide

### Community 131 - "developer_text"
Cohesion: 0.05
Nodes (4): developer_text(), ButtonGroup, offered_sections(), OpenFavoritePage

### Community 135 - "confirm_dialog"
Cohesion: 0.06
Nodes (9): ClearSavedWorkspaceInputs, DeleteAllUserData, DeleteAllWorkspaceSavedData, SavePacketColumnsAsDefault, RefreshCurrentPage, ResetCurrentPageToDefaults, ResetSavedWorkspaceLayout, WorkspaceSaveResetButton (+1 more)

### Community 137 - "AnimationManager"
Cohesion: 0.07
Nodes (4): AnimationManager, CallbackRegistry, ClickManager, _GlobalClickFilter

### Community 149 - "combined.py"
Cohesion: 0.33
Nodes (3): align_decimals(), format_number(), fraction_width()

### Community 150 - "widgets/__init__.py"
Cohesion: 0.03
Nodes (15): NetworkDiagramCanvas, StripChart, Scrollable, TextArea, panel(), Builder, Builder, Builder (+7 more)

### Community 151 - ".__init__"
Cohesion: 0.13
Nodes (5): status(), kind_color(), clicked(), sheet(), session_stamp()

### Community 155 - "Wifi"
Cohesion: 0.09
Nodes (7): _in_nm_context(), Wifi, finish(), on_activated(), on_state_changed(), on_timeout(), cached()

### Community 156 - ".strip_chart_layout"
Cohesion: 0.20
Nodes (4): choose_time_step(), decimals_for_step(), format_max_decimals(), format_tick()

### Community 159 - "paint_panel"
Cohesion: 0.11
Nodes (4): bar_inset(), minimized_thickness(), _Peek, paint_panel()

### Community 160 - "MainWindow"
Cohesion: 0.08
Nodes (3): MainWindow, NativeFrame, WindowEdges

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

### Community 186 - ".play"
Cohesion: 0.60
Nodes (3): covered(), settle(), uncovered()

### Community 187 - "ButtonModal"
Cohesion: 0.12
Nodes (6): EditModelStyle, EditStripChartStyle, EditWorkspaceAvailability, RefreshAndCloseOverlay, SettingsOverlayButton, ButtonModal

### Community 190 - "ToggleButton"
Cohesion: 0.05
Nodes (8): ToggleButton, PausePacketConsole, StreamIncomingPacketsToMcap, ToggleDebugLabels, ToggleFullscreen, ToggleLightDarkMode, ToggleNetworkGraphRingView, ToggleStripChartAutoFit

### Community 193 - ".authored_weights"
Cohesion: 0.33
Nodes (3): valid(), walk(), walk()

### Community 196 - "Cyber-ICS Training Platform"
Cohesion: 0.22
Nodes (6): graphify, Cyber-ICS Training Platform, Intended use, Prebuilt Windows exe, Repository layout, The game lives in [`game/`](game/)

### Community 204 - "._scan_for_networks"
Cohesion: 0.36
Nodes (4): finish(), on_last_scan_changed(), on_scanned(), on_timeout()

### Community 208 - "DockArea"
Cohesion: 0.07
Nodes (3): DockArea, visit(), drain_evenly()

### Community 209 - "Table"
Cohesion: 0.29
Nodes (4): Table, fill_order(), key(), spread_order()

### Community 214 - "os"
Cohesion: 0.06
Nodes (7): build_name(), main(), write_build_info(), flush(), flush_all(), run(), __getattr__()

### Community 224 - "menu_bar.py"
Cohesion: 0.05
Nodes (15): bare_icon(), global_buttons(), icon_button(), bar_button_height(), CornerControls, draw_window_bar_line(), SquareButtons, _Strip (+7 more)

### Community 226 - "BaseForm"
Cohesion: 0.11
Nodes (15): BaseForm, FlagsForm, HVACFlagsForm, SubmarineFlagsForm, HVACKalmanToggleForm, SubmarineKalmanToggleForm, APConnectForm, APTunnelForm (+7 more)

### Community 229 - "important_buttons/__init__.py"
Cohesion: 0.03
Nodes (31): AbortAllNetworkActions, ImportantButton, open_in_browser(), PanelButton, ChooseShownModbusTableForms, ClearAllCapturedBufferData, ClearModbusAndModelData, ClearNetworkHosts (+23 more)

### Community 235 - "NMapper"
Cohesion: 0.14
Nodes (3): NMapper, InterfaceManager, job()

### Community 253 - "MenuBar"
Cohesion: 0.04
Nodes (4): OpenPauseMenu, _FollowResize, MenuBar, _RightZoneRoom

## Knowledge Gaps
- **154 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ContextManager` connect `ContextManager` to `.start_session`, `developer_text`, `ProcessManager`, `confirm_dialog`, `save_layout_as_default.py`, `AnimationManager`, `math`, `combined.py`, `widgets/__init__.py`, `ShiftWheel`, `docking.py`, `LocalizationManager`, `config_editor.py`, `quit_application.py`, `Style`, `Preferences`, `.save_current_page`, `PageManager`, `Performance`, `ButtonModal`, `KeyBinds`, `Router`, `InputManager`, `buffer_manager.py`, `.discover`, `.reload_preferences`, `Process`, `ToggleBookmark`, `Toasts`, `menu_bar.py`, `BaseForm`, `important_buttons/__init__.py`, `Json`, `CheckboxOverlay`, `SmoothWheel`?**
  _High betweenness centrality (0.265) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `ContextManager` (e.g. with `AnimationManager` and `ClickManager`) actually correct?**
  _`ContextManager` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `.__init__` be split into smaller, more focused modules?**
  _Cohesion score 0.10507246376811594 - nodes in this community are weakly interconnected._
- **Why does `Style` connect `Style` to `.start_session`, `.lift_button`, `.preset_name`, `.material`, `.texture_brush`, `important_buttons/__init__.py`, `.theme_family`, `developer_text`, `menu_bar.py`, `ContextManager`, `.save_theme`, `.overlay_shadow`, `._build_stylesheet`, `_DressedWidgets`, `SettingsSection`, `ButtonModal`, `Overlay`?**
  _High betweenness centrality (0.087) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Style` (e.g. with `ContextManager` and `SettingsSection`) actually correct?**
  _`Style` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `FileStream` be split into smaller, more focused modules?**
  _Cohesion score 0.11578947368421053 - nodes in this community are weakly interconnected._
- **Why does `Draw` connect `Draw` to `.__init__`, `Camera`, `math`, `._draw_line`, `.arrow`, `.circle`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._