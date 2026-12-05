# Graph Report - cybersecurity-game  (2026-12-04)

## Corpus Check
- 313 files · ~272,075 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 32 file(s) not represented in the graph (top: .ino 8, .pcap 5, .pcapng 4)

## Summary
- 4794 nodes · 10006 edges · 239 communities (89 shown, 150 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 465 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c4e3fa10`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- .__init__
- important_buttons/__init__.py
- .fill_base
- MetaPacket
- ContextManager
- ProcessManager
- save_columns_as_default.py
- describe.py
- geometry.py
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
- .add_setting_row
- PacketColumnsModal
- AttackHMI_relay_ramp_attack.py
- FindBar
- App
- Style
- Draw
- ChoiceList
- ConfigEditor
- walk
- LocalizationManager
- .save_theme
- config_editor.py
- WifiForm
- .apply_theme
- WifiBaseClass
- HVACChart
- QWidget
- MetaStatus
- LayoutEditor
- CombinedTable
- _DressedWidgets
- Preferences
- CheckboxOverlay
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
- Attack
- CycleBox
- themes.py
- Camera
- DefenderModbusBuffer
- Constellation
- WindowControls
- FlowLayout
- SettingsPage
- DragHandle
- wifi_windows.py
- filter_overlay.py
- VisualPalette
- .refresh_usage
- buffer_manager.py
- Draw
- _Chip
- Prod/Host_API.py
- PauseMenu
- .__init__
- menu_bar.py
- Toasts
- Camera
- NoteBrowser
- VectorField
- palette_generator.py
- _SashCorners
- compile_filter
- WindowEdges
- StatusBell
- pyside6_qtcore
- SummaryDrawer
- .collect
- Json
- ._draw_text
- ComboColumn
- .fixed_width_wrapper
- _Grip
- ToggleButton
- MapBuffer
- ArpSpoofer
- .add_deadspace
- SmoothWheel
- WrapLayout
- LinkToPage
- StripChartBase
- ap_commands.py
- .fill
- QWidget
- _Dim
- .__init__
- .columnconfigure
- .__init__
- Denier
- QRect
- developer_text
- SectionCard
- .__init__
- Builder
- confirm_dialog
- Replay
- context_manager.py
- GrowingButton
- WorkspaceSelectPage
- MitmTable
- NetFilterQueue
- PopupWindow
- MaterialEditor
- .__init__
- .build_summary
- core/transforms.py
- APPoller
- combined.py
- widgets/__init__.py
- .__init__
- ShiftWheel
- app_core/__init__.py
- MaterialEditorPopup
- Wifi
- .strip_chart_layout
- PopupEntrance
- RefreshCurrentPage
- _Peek
- MainWindow
- NoteCache
- Master
- Slave
- Visual
- .new_tab
- WindowBarButton
- IP Forwarding
- Builder
- is_column_available
- Install NMap
- StatusBuffer
- .build_menu_bar_section
- NMap Scan Failed
- Wi-Fi Control Unavailable
- .save_current_page
- PageManager
- .prepare_page_config
- SelectRegisterPreset
- ButtonModal
- DragPayload
- ModalWindow
- Scrim
- .theme_info
- .authored_weights
- docking.py
- Can't Reach the Access Point
- Cyber-ICS Training Platform
- Host Not Found
- ARP Spoof Error
- Overlay
- PooledCanvasMixin
- Capture File Error
- DoS Attack Didn't Start
- ._scan_for_networks
- NFQ Error
- ConfigureThisWorkspace
- No Network Connection
- DockArea
- Table
- No Wi-Fi Adapter
- Sniffer Didn't Start
- GoForwardToNextPage
- os
- Wi-Fi Connection Failed
- bare_icon
- Network Not Found
- No Saved Connection
- DenseMesh
- Wi-Fi Is Off
- WinDivert Couldn't Open
- ModeForm
- WindowDrag
- pyside6_qtwidgets
- from_tree
- ImportantButton
- to_tree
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

## Communities (239 total, 150 thin omitted)

### Community 0 - ".__init__"
Cohesion: 0.11
Nodes (6): frame_callback(), sprite(), sprite_enabled(), frame_callback(), sprite(), sprite_enabled()

### Community 1 - "important_buttons/__init__.py"
Cohesion: 0.06
Nodes (10): AbortAllNetworkActions, ClearSavedWorkspaceInputs, EditNetworkHosts, LoadSettingsPresetFile, OpenPauseMenu, OpenSettingsPage, ResetSavedWorkspaceLayout, SaveCurrentPacketBufferToMcap (+2 more)

### Community 2 - ".fill_base"
Cohesion: 0.12
Nodes (6): paint_abyss(), paint_noise_gradient(), paint_plasma(), _paint_through(), pyramid_blur(), value_noise()

### Community 3 - "MetaPacket"
Cohesion: 0.06
Nodes (5): Channel, NetworkGraph, Transaction, TransactionManager, MetaPacket

### Community 4 - "ContextManager"
Cohesion: 0.09
Nodes (7): ContextManager, Canvas, DefenderWorldMap, House, NetworkDiagramCanvas, WorldMap, Builder

### Community 7 - "save_columns_as_default.py"
Cohesion: 0.08
Nodes (6): SavePacketColumnsAsDefault, _SaveLayoutAsDefault, SaveLayoutShapeAsDefault, SaveLayoutWeightsAsDefault, ShowHelpMessage, message()

### Community 8 - "describe.py"
Cohesion: 0.07
Nodes (29): dhcp_type(), dns_answers(), dns_question(), endpoints(), frame_kind(), handshake_message(), info(), is_dot11_control() (+21 more)

### Community 9 - "geometry.py"
Cohesion: 0.13
Nodes (6): apply_scale_about(), get_arc_points(), get_bearing(), rotate(), scale(), translate()

### Community 10 - "Report"
Cohesion: 0.16
Nodes (3): Report, _escape(), open_notice()

### Community 11 - "VariableModal"
Cohesion: 0.24
Nodes (3): VariableModal, autosave(), reset_all()

### Community 12 - "Footer"
Cohesion: 0.06
Nodes (8): BuildInfo, git(), _FollowResize, Footer, on_off(), _Quiet, set_text(), tooltip()

### Community 13 - "FilterModal"
Cohesion: 0.09
Nodes (3): FilterModal, label_key(), value_key()

### Community 14 - "Panes"
Cohesion: 0.10
Nodes (3): _SashLight, _PaneContainer, Panes

### Community 15 - "Dev/Host_API.py"
Cohesion: 0.22
Nodes (8): api_data(), dashboard(), _parse_packet(), receive_data(), send_command(), set_encryption(), set_target(), status()

### Community 16 - "ToastCard"
Cohesion: 0.14
Nodes (3): NoticeContent, _Swallowed, ToastCard

### Community 18 - "PacketTreeview"
Cohesion: 0.07
Nodes (4): parse(), Parser, Builder, PacketTreeview

### Community 20 - "PacketBuffer"
Cohesion: 0.09
Nodes (3): _default_gateway_ip(), _is_global(), PacketBuffer

### Community 22 - "NewWorkspaceDialog"
Cohesion: 0.15
Nodes (3): DeleteWorkspaceDialog, NewWorkspaceDialog, RenameWorkspaceDialog

### Community 23 - "SessionRecorder"
Cohesion: 0.05
Nodes (14): link_of(), action(), dumps(), header(), mark(), packet(), packet_from_meta(), poll() (+6 more)

### Community 24 - "WorkspaceSorter"
Cohesion: 0.11
Nodes (4): WorkspaceSorter, delete(), create(), rename()

### Community 26 - "SettingsSection"
Cohesion: 0.10
Nodes (4): checked_value(), is_checked(), SettingsSection, save()

### Community 29 - "PacketColumnsModal"
Cohesion: 0.12
Nodes (6): RowZone, column_category(), PacketColumnsModal, autosave(), save(), on_change()

### Community 31 - "FindBar"
Cohesion: 0.09
Nodes (3): FindBar, walk(), FindField

### Community 39 - "walk"
Cohesion: 0.12
Nodes (12): add_tab(), find(), is_split(), leaf_of(), move_panel(), new_id(), normalize(), tidy() (+4 more)

### Community 42 - "config_editor.py"
Cohesion: 0.14
Nodes (10): draw_vessel(), delete_workspace(), drop_unused_labels(), make_workspace(), relist_workspace(), rename_workspace(), workspace_folder(), workspace_labels() (+2 more)

### Community 43 - "WifiForm"
Cohesion: 0.08
Nodes (4): set_enabled(), set_read_only(), set_text(), WifiForm

### Community 46 - "HVACChart"
Cohesion: 0.10
Nodes (4): DefenderHVACChart, follow_theme(), HVACChart, SniffedHVACChart

### Community 47 - "QWidget"
Cohesion: 0.09
Nodes (3): _LentPlaceholder, _SideStrip, TabbedPane

### Community 53 - "CheckboxOverlay"
Cohesion: 0.11
Nodes (7): PanelButton, CheckboxOverlay, ChooseShownDefenderFlagForms, ChooseShownDefenderModbusForms, ChooseShownModbusTableForms, ChooseShownNetworkActionForms, ChooseShownPacketConsoleColumns

### Community 54 - "frame_callback"
Cohesion: 0.15
Nodes (9): _edge_distance(), display_name(), draw_arrow(), draw_chip(), draw_label(), frame_callback(), label_size(), place() (+1 more)

### Community 55 - "HostModal"
Cohesion: 0.16
Nodes (5): HostModal, autosave(), autosave(), reset_all(), shown()

### Community 64 - "FadeIn"
Cohesion: 0.12
Nodes (6): DesktopFade, FadeIn, covered(), settle(), uncovered(), FadeOut

### Community 67 - ".leaf"
Cohesion: 0.13
Nodes (4): read_note(), refresh_preview(), add(), is_switch()

### Community 69 - "SlidersForm"
Cohesion: 0.12
Nodes (5): push_submarine_settings(), submarine_settings_synced(), ShiftWheelSlider, SlidersForm, slider_callback()

### Community 71 - "Attack"
Cohesion: 0.18
Nodes (3): Attack, PreAttack, toggle_IP_Forward

### Community 73 - "themes.py"
Cohesion: 0.15
Nodes (9): button_radius(), is_hex(), _old_palette(), read_gradient(), read_theme(), resolve_materials(), shade(), style_setting() (+1 more)

### Community 75 - "DefenderModbusBuffer"
Cohesion: 0.07
Nodes (3): DefenderMapBuffer, DefenderModbusBuffer, _PollUnpacker

### Community 81 - "SettingsPage"
Cohesion: 0.05
Nodes (4): SettingsPage, save(), on_change(), SettingsSection

### Community 83 - "wifi_windows.py"
Cohesion: 0.09
Nodes (20): DOT11_SSID, GUID, _guid_bytes(), _list_item(), finish(), on_notification(), WLAN_ASSOCIATION_ATTRIBUTES, WLAN_AVAILABLE_NETWORK (+12 more)

### Community 84 - "filter_overlay.py"
Cohesion: 0.14
Nodes (11): conjugate(), empty_state(), Field, FilterError, join_pair(), normal_value(), quote(), split_outside_quotes() (+3 more)

### Community 88 - "buffer_manager.py"
Cohesion: 0.05
Nodes (5): Buffer, _resolve_local_mac(), Notice, Process, FileStream

### Community 91 - "Prod/Host_API.py"
Cohesion: 0.21
Nodes (7): api_data(), dashboard(), _parse_packet(), receive_data(), send_command(), set_encryption(), status()

### Community 94 - "menu_bar.py"
Cohesion: 0.09
Nodes (9): ButtonGroup, offered_sections(), ToggleBookmark, global_buttons(), draw_window_bar_line(), _Strip, window_bar_button_height(), window_bar_height() (+1 more)

### Community 99 - "palette_generator.py"
Cohesion: 0.24
Nodes (9): _at_lightness(), borders(), contrast(), generate(), _hex(), _hls(), inset(), lightness() (+1 more)

### Community 101 - "compile_filter"
Cohesion: 0.14
Nodes (9): compile_filter(), build(), between(), side(), end(), end_matches(), nickname(), is_broadcast() (+1 more)

### Community 105 - "pyside6_qtcore"
Cohesion: 0.11
Nodes (5): gradient_points(), nice_number(), nice_ticks(), MarkdownModal, background_choices()

### Community 107 - ".collect"
Cohesion: 0.15
Nodes (3): read(), remove_nested(), set_nested()

### Community 108 - "Json"
Cohesion: 0.08
Nodes (4): Json, _dialog_parent(), file_dialog(), Paths

### Community 112 - "_Grip"
Cohesion: 0.15
Nodes (3): _Grip, _SashGrip, _ShadowWatch

### Community 113 - "ToggleButton"
Cohesion: 0.05
Nodes (7): ToggleButton, PausePacketConsole, StreamIncomingPacketsToMcap, ToggleDebugLabels, ToggleFullscreen, ToggleNetworkGraphRingView, ToggleStripChartAutoFit

### Community 121 - "ap_commands.py"
Cohesion: 0.15
Nodes (16): ap_tunnel_enabled(), ap_tunnel_key(), encryption_enabled(), encryption_key(), hvac_kalman_enabled(), _hvac_send(), kalman_enabled(), push_hvac_settings() (+8 more)

### Community 122 - ".fill"
Cohesion: 0.23
Nodes (9): page_tokens(), build_nav(), go(), on_filter(), refresh(), render(), shown(), start() (+1 more)

### Community 123 - "QWidget"
Cohesion: 0.13
Nodes (4): HideEffect, Layer, PageTransition, TransitionOverlay

### Community 124 - "_Dim"
Cohesion: 0.11
Nodes (4): _Dim, _Drawer, _FollowResize, _OnHide

### Community 131 - "developer_text"
Cohesion: 0.06
Nodes (3): developer_text(), OpenFavoritePage, ToggleLightDarkMode

### Community 132 - "SectionCard"
Cohesion: 0.11
Nodes (4): CategoryChip, checkbox(), SectionCard, WorkspaceChip

### Community 135 - "confirm_dialog"
Cohesion: 0.09
Nodes (6): DeleteAllUserData, DeleteAllWorkspaceSavedData, ask_to_quit(), QuitApplication, ResetCurrentPageToDefaults, confirm_dialog()

### Community 136 - "Replay"
Cohesion: 0.09
Nodes (3): dissect(), decode(), Replay

### Community 137 - "context_manager.py"
Cohesion: 0.06
Nodes (5): AnimationManager, CallbackRegistry, ClickManager, _GlobalClickFilter, PreferencesData

### Community 142 - "NetFilterQueue"
Cohesion: 0.10
Nodes (3): NetFilterQueueBaseClass, NetFilterQueue, NetFilterQueue

### Community 147 - "core/transforms.py"
Cohesion: 0.19
Nodes (6): affine(), padded_fit_uniform(), padded_fit_uniform_reverse(), shorten_line(), zoom_and_pan(), zoom_and_pan_reverse()

### Community 148 - "APPoller"
Cohesion: 0.08
Nodes (3): APPoller, Sniffer, Loader

### Community 149 - "combined.py"
Cohesion: 0.29
Nodes (3): align_decimals(), format_number(), fraction_width()

### Community 150 - "widgets/__init__.py"
Cohesion: 0.06
Nodes (11): StripChart, form_order(), Scrollable, TextArea, panel(), HVACSlidersForm, SubmarineSlidersForm, Builder (+3 more)

### Community 151 - ".__init__"
Cohesion: 0.16
Nodes (3): kind_color(), sheet(), session_stamp()

### Community 153 - "app_core/__init__.py"
Cohesion: 0.06
Nodes (6): TitlePage, WorkspacePage, NotFound, Page, TitleFooter, TitleMenu

### Community 155 - "Wifi"
Cohesion: 0.08
Nodes (7): _in_nm_context(), Wifi, finish(), on_activated(), on_state_changed(), on_timeout(), cached()

### Community 156 - ".strip_chart_layout"
Cohesion: 0.20
Nodes (4): choose_time_step(), decimals_for_step(), format_max_decimals(), format_tick()

### Community 158 - "RefreshCurrentPage"
Cohesion: 0.21
Nodes (3): RefreshCurrentPage, EditWorkspaceAvailability, RefreshAndCloseOverlay

### Community 168 - "WindowBarButton"
Cohesion: 0.11
Nodes (6): bar_inset(), minimized_thickness(), paint_mark(), PeekArrow, bar_button_height(), WindowBarButton

### Community 169 - "IP Forwarding"
Cohesion: 0.40
Nodes (4): IP Forwarding, Linux, macOS / other systems, Windows

### Community 175 - "is_column_available"
Cohesion: 0.28
Nodes (4): column_position(), is_column_available(), shown_columns(), tray_columns()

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
Cohesion: 0.16
Nodes (3): EditModelStyle, EditStripChartStyle, ButtonModal

### Community 193 - ".authored_weights"
Cohesion: 0.33
Nodes (3): valid(), walk(), walk()

### Community 194 - "docking.py"
Cohesion: 0.14
Nodes (3): blurred_shape(), paint_panel(), surface_shadow()

### Community 196 - "Cyber-ICS Training Platform"
Cohesion: 0.22
Nodes (6): graphify, Cyber-ICS Training Platform, Intended use, Prebuilt Windows exe, Repository layout, The game lives in [`game/`](game/)

### Community 199 - "Overlay"
Cohesion: 0.08
Nodes (4): SelectBackground, SelectColorTheme, SettingsOverlayButton, Overlay

### Community 204 - "._scan_for_networks"
Cohesion: 0.36
Nodes (4): finish(), on_last_scan_changed(), on_scanned(), on_timeout()

### Community 208 - "DockArea"
Cohesion: 0.08
Nodes (3): DockArea, visit(), drain_evenly()

### Community 209 - "Table"
Cohesion: 0.29
Nodes (4): Table, fill_order(), key(), spread_order()

### Community 214 - "os"
Cohesion: 0.07
Nodes (6): build_name(), main(), write_build_info(), flush(), flush_all(), run()

### Community 224 - "WindowDrag"
Cohesion: 0.14
Nodes (3): SquareButtons, toggle_maximized(), WindowDrag

### Community 226 - "pyside6_qtwidgets"
Cohesion: 0.11
Nodes (16): BaseForm, FlagsForm, HVACFlagsForm, SubmarineFlagsForm, HVACKalmanToggleForm, KalmanToggleForm, SubmarineKalmanToggleForm, APConnectForm (+8 more)

### Community 228 - "from_tree"
Cohesion: 0.50
Nodes (3): from_tree(), split(), leaf()

### Community 229 - "ImportantButton"
Cohesion: 0.04
Nodes (21): ImportantButton, open_in_browser(), ClearAllCapturedBufferData, ClearModbusAndModelData, ClearNetworkHosts, ClearPacketConsole, EditModbusRegisterDisplay, FilterPacketConsole (+13 more)

### Community 235 - "NMapper"
Cohesion: 0.14
Nodes (3): NMapper, InterfaceManager, job()

## Knowledge Gaps
- **150 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ContextManager` connect `ContextManager` to `important_buttons/__init__.py`, `developer_text`, `ProcessManager`, `save_columns_as_default.py`, `confirm_dialog`, `context_manager.py`, `PacketBuffer`, `combined.py`, `widgets/__init__.py`, `ShiftWheel`, `app_core/__init__.py`, `Style`, `LocalizationManager`, `config_editor.py`, `Preferences`, `CheckboxOverlay`, `PageManager`, `Performance`, `KeyBinds`, `Router`, `docking.py`, `InputManager`, `ConfigureThisWorkspace`, `filter_overlay.py`, `.reload_preferences`, `GoForwardToNextPage`, `buffer_manager.py`, `menu_bar.py`, `Toasts`, `pyside6_qtwidgets`, `ImportantButton`, `pyside6_qtcore`, `Json`, `SmoothWheel`, `LinkToPage`?**
  _High betweenness centrality (0.254) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `ContextManager` (e.g. with `AnimationManager` and `ClickManager`) actually correct?**
  _`ContextManager` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `.__init__` be split into smaller, more focused modules?**
  _Cohesion score 0.10507246376811594 - nodes in this community are weakly interconnected._
- **Why does `Style` connect `Style` to `.theme_info`, `.setting`, `.material`, `ContextManager`, `ImportantButton`, `.theme_family`, `developer_text`, `Overlay`, `context_manager.py`, `pyside6_qtcore`, `.save_theme`, `.apply_theme`, `._build_stylesheet`, `_DressedWidgets`, `.lift_button`, `SettingsSection`, `menu_bar.py`?**
  _High betweenness centrality (0.086) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Style` (e.g. with `ContextManager` and `SettingsSection`) actually correct?**
  _`Style` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `important_buttons/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06342494714587738 - nodes in this community are weakly interconnected._
- **Why does `Draw` connect `Draw` to `.__init__`, `Camera`, `ContextManager`, `.circle`, `._draw_text`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._