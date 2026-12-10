# Graph Report - cybersecurity-game  (2026-12-10)

## Corpus Check
- 350 files · ~285,854 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 32 file(s) not represented in the graph (top: .ino 8, .pcap 5, .pcapng 4)

## Summary
- 5152 nodes · 10314 edges · 283 communities (90 shown, 193 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 520 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ab145fe4`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- .__init__
- .card
- Process
- .get
- DockArea
- confirm_dialog
- describe.py
- geometry.py
- Report
- _ZoomButton
- Footer
- FilterModal
- Panes
- ap_commands.py
- ._build_stylesheet
- VisualPalette
- NetworkMesh
- ConfigEditor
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
- filter_overlay.py
- Style
- .__init__
- GuideModal
- Draw
- ButtonModal
- overlay.py
- _DrawerLayout
- LocalizationManager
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
- .field_options
- PanelButton
- HostModal
- Performance
- style.py
- wifi_windows.py
- ButtonGroup
- Modify
- KeyBinds
- .add_setting_row
- Builder
- app.py
- .restyle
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
- ListZone
- ElidingLabel
- DropZone
- .color
- ShiftWheel
- time
- Draw
- FadeOut
- MapBuffer
- PauseMenu
- .show_toast
- .build_tabs
- Camera
- NoteBrowser
- VectorField
- palette_generator.py
- .build_summary
- MaterialEditorPopup
- FilterError
- Rows
- blurred_shape
- FooterModal
- SummaryDrawer
- Json
- ._draw_text
- ComboColumn
- .columnconfigure
- _Grip
- ToggleButton
- MetaPacket
- .collect
- MainWindow
- SmoothWheel
- Scanlines
- StripChartBase
- TabStrip
- .fill
- Router
- .build_graphics_tab
- FileStream
- save_layout_as_default.py
- MenuBar
- Denier
- QRect
- Canvas
- AnimationManager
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
- .new_tab
- Builder
- .add_deadspace
- SectionCard
- MitmTable
- kind_color
- TextArea
- APPoller
- .build_menu_bar_section
- Wifi
- time_core/transforms.py
- columns_overlay.py
- QuickChoice
- widgets/__init__.py
- Attack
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
- bare_icon
- Install NMap
- Developer Setup
- NMap Scan Failed
- Wi-Fi Control Unavailable
- Index
- .save_current_page
- .prepare_page_config
- Toasts
- _RightZoneRoom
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
- .build_description_tab
- NFQ Error
- _FollowResize
- No Network Connection
- walk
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
- docking.py
- important_buttons/__init__.py
- style_tables
- InterfaceManager
- 1. Title Page
- pyside6_qtcore
- defender_flag_panel/_builder.py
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
- ModeForm
- SelectRegisterPreset
- .button
- DenseMesh

## God Nodes (most connected - your core abstractions)
1. `ContextManager` - 143 edges
2. `ImportantButton` - 120 edges
3. `Style` - 106 edges
4. `Overlay` - 75 edges
5. `ConfigEditor` - 62 edges
6. `BaseForm` - 62 edges
7. `MetaPacket` - 59 edges
8. `Footer` - 59 edges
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

## Communities (283 total, 193 thin omitted)

### Community 0 - ".__init__"
Cohesion: 0.33
Nodes (3): frame_callback(), sprite(), sprite_enabled()

### Community 2 - "Process"
Cohesion: 0.05
Nodes (7): flush(), flush_all(), run(), Buffer, Sniffer, ProcessManager, Process

### Community 7 - "confirm_dialog"
Cohesion: 0.05
Nodes (11): ClearSavedWorkspaceInputs, DeleteAllUserData, DeleteAllWorkspaceSavedData, SavePacketColumnsAsDefault, ask_to_quit(), QuitApplication, RefreshCurrentPage, ResetCurrentPageToDefaults (+3 more)

### Community 8 - "describe.py"
Cohesion: 0.07
Nodes (30): dhcp_type(), dns_answers(), dns_question(), endpoints(), frame_kind(), handshake_message(), info(), is_dot11_control() (+22 more)

### Community 9 - "geometry.py"
Cohesion: 0.09
Nodes (11): affine(), apply_scale_about(), get_arc_points(), get_bearing(), rotate(), scale(), translate(), padded_fit_uniform() (+3 more)

### Community 11 - "_ZoomButton"
Cohesion: 0.17
Nodes (4): ResetZoom, _ZoomButton, ZoomIn, ZoomOut

### Community 14 - "Panes"
Cohesion: 0.10
Nodes (3): _SashCorners, _SashLight, Panes

### Community 15 - "ap_commands.py"
Cohesion: 0.07
Nodes (33): api_data(), dashboard(), _parse_packet(), receive_data(), send_command(), set_encryption(), set_target(), status() (+25 more)

### Community 18 - "VisualPalette"
Cohesion: 0.08
Nodes (9): draw_vessel(), paint_abyss(), paint_noise_gradient(), paint_plasma(), _paint_through(), value_noise(), Visual, VisualPalette (+1 more)

### Community 22 - "FlowLayout"
Cohesion: 0.05
Nodes (4): FlowLayout, WrapLayout, _Gaps, Builder

### Community 23 - "SessionRecorder"
Cohesion: 0.07
Nodes (3): RecordFilter, RetentionPolicy, SessionRecorder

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
Cohesion: 0.13
Nodes (4): RowZone, column_category(), PacketColumnsModal, autosave()

### Community 31 - "FindBar"
Cohesion: 0.09
Nodes (3): FindBar, walk(), FindField

### Community 32 - "filter_overlay.py"
Cohesion: 0.18
Nodes (10): conjugate(), empty_state(), Field, join_pair(), normal_value(), quote(), split_outside_quotes(), split_pair() (+2 more)

### Community 34 - ".__init__"
Cohesion: 0.08
Nodes (3): DefenderMapBuffer, HouseBuffer, StatusBuffer

### Community 35 - "GuideModal"
Cohesion: 0.07
Nodes (4): Chapter, GuideBook, GuideModal, heading_blocks()

### Community 37 - "ButtonModal"
Cohesion: 0.11
Nodes (6): EditModelStyle, EditStripChartStyle, EditWorkspaceAvailability, RefreshAndCloseOverlay, SettingsOverlayButton, ButtonModal

### Community 38 - "overlay.py"
Cohesion: 0.29
Nodes (4): _reopen_key(), reopen_overlays(), _shown_triggers(), take_open_overlays()

### Community 42 - "config_editor.py"
Cohesion: 0.05
Nodes (17): delete_workspace(), DeleteWorkspaceDialog, drop_unused_labels(), make_workspace(), NewWorkspaceDialog, relist_workspace(), rename_workspace(), RenameWorkspaceDialog (+9 more)

### Community 43 - "WifiForm"
Cohesion: 0.11
Nodes (4): set_enabled(), set_read_only(), set_text(), WifiForm

### Community 44 - "compile_filter"
Cohesion: 0.16
Nodes (8): compile_filter(), build(), between(), side(), end(), end_matches(), nickname(), is_broadcast()

### Community 46 - "HVACChart"
Cohesion: 0.08
Nodes (4): DefenderHVACChart, follow_theme(), HVACChart, SniffedHVACChart

### Community 47 - "QWidget"
Cohesion: 0.06
Nodes (8): bar_inset(), _LentPlaceholder, minimized_thickness(), paint_mark(), PeekArrow, _SideStrip, _SideTitle, TabbedPane

### Community 48 - "paint_panel"
Cohesion: 0.10
Nodes (3): _Peek, paint_panel(), surface_shadow()

### Community 50 - "CombinedTable"
Cohesion: 0.05
Nodes (15): _edge_distance(), display_name(), draw_arrow(), draw_chip(), draw_label(), frame_callback(), label_size(), place() (+7 more)

### Community 54 - "PanelButton"
Cohesion: 0.12
Nodes (6): PanelButton, ChooseShownDefenderFlagForms, ChooseShownDefenderModbusForms, ChooseShownModbusTableForms, ChooseShownNetworkActionForms, ChooseShownPacketConsoleColumns

### Community 55 - "HostModal"
Cohesion: 0.15
Nodes (5): HostModal, autosave(), autosave(), reset_all(), shown()

### Community 57 - "style.py"
Cohesion: 0.11
Nodes (12): button_radius(), gradient_points(), is_hex(), mode_info(), _old_palette(), read_gradient(), read_theme(), resolve_materials() (+4 more)

### Community 58 - "wifi_windows.py"
Cohesion: 0.06
Nodes (22): DOT11_SSID, GUID, _guid_bytes(), _list_item(), Wifi, finish(), on_notification(), on_notification() (+14 more)

### Community 59 - "ButtonGroup"
Cohesion: 0.05
Nodes (4): ButtonGroup, offered_sections(), align_labels(), Section

### Community 65 - "app.py"
Cohesion: 0.08
Nodes (8): App, FadeIn, covered(), settle(), uncovered(), PopupEntrance, WindowReveal, __getattr__()

### Community 66 - ".restyle"
Cohesion: 0.13
Nodes (3): _ComboLists, _StyledComboItems, StyleSignals

### Community 69 - "SlidersForm"
Cohesion: 0.14
Nodes (3): ShiftWheelSlider, SlidersForm, slider_callback()

### Community 71 - "PacketBuffer"
Cohesion: 0.08
Nodes (4): _default_gateway_ip(), _is_global(), NetworkGraph, PacketBuffer

### Community 80 - "ContextManager"
Cohesion: 0.08
Nodes (19): ContextManager, DefenderWorldMap, House, WorldMap, form_order(), BaseForm, HVACSlidersForm, SubmarineSlidersForm (+11 more)

### Community 88 - "time"
Cohesion: 0.12
Nodes (14): link_of(), action(), decode(), dumps(), header(), mark(), packet(), packet_from_meta() (+6 more)

### Community 92 - "PauseMenu"
Cohesion: 0.05
Nodes (5): _Dim, _Drawer, _FollowResize, _OnHide, PauseMenu

### Community 99 - "palette_generator.py"
Cohesion: 0.24
Nodes (9): _at_lightness(), borders(), contrast(), generate(), _hex(), _hls(), inset(), lightness() (+1 more)

### Community 102 - "FilterError"
Cohesion: 0.25
Nodes (4): FilterError, parse(), Parser, tokenize()

### Community 108 - "Json"
Cohesion: 0.08
Nodes (4): Json, _dialog_parent(), file_dialog(), Paths

### Community 112 - "_Grip"
Cohesion: 0.15
Nodes (3): _Grip, _SashGrip, _ShadowWatch

### Community 113 - "ToggleButton"
Cohesion: 0.05
Nodes (7): ToggleButton, PausePacketConsole, StreamIncomingPacketsToMcap, ToggleDebugLabels, ToggleFullscreen, ToggleNetworkGraphRingView, ToggleStripChartAutoFit

### Community 114 - "MetaPacket"
Cohesion: 0.06
Nodes (6): Channel, ModbusBuffer, MetaPacket, _resolve_local_mac(), NetFilterQueueBaseClass, NetworkDiagramCanvas

### Community 116 - "MainWindow"
Cohesion: 0.07
Nodes (3): MainWindow, NativeFrame, WindowEdges

### Community 122 - ".fill"
Cohesion: 0.23
Nodes (9): page_tokens(), build_nav(), go(), on_filter(), refresh(), render(), shown(), start() (+1 more)

### Community 123 - "Router"
Cohesion: 0.07
Nodes (5): Router, HideEffect, Layer, PageTransition, TransitionOverlay

### Community 127 - "save_layout_as_default.py"
Cohesion: 0.17
Nodes (4): _SaveLayoutAsDefault, SaveLayoutShapeAsDefault, SaveLayoutWeightsAsDefault, message()

### Community 130 - "QRect"
Cohesion: 0.08
Nodes (3): _Chip, _DropPreview, DropTarget

### Community 132 - "AnimationManager"
Cohesion: 0.06
Nodes (4): AnimationManager, CallbackRegistry, ClickManager, _GlobalClickFilter

### Community 136 - "Replay"
Cohesion: 0.07
Nodes (3): Notice, Replay, read()

### Community 140 - "VariableModal"
Cohesion: 0.20
Nodes (3): VariableModal, autosave(), reset_all()

### Community 148 - "SectionCard"
Cohesion: 0.11
Nodes (4): CategoryChip, checkbox(), SectionCard, WorkspaceChip

### Community 151 - "kind_color"
Cohesion: 0.22
Nodes (3): kind_color(), sheet(), session_stamp()

### Community 155 - "Wifi"
Cohesion: 0.06
Nodes (11): _in_nm_context(), Wifi, finish(), on_activated(), on_state_changed(), on_timeout(), cached(), finish() (+3 more)

### Community 156 - "time_core/transforms.py"
Cohesion: 0.17
Nodes (6): choose_time_step(), decimals_for_step(), format_max_decimals(), format_tick(), nice_number(), nice_ticks()

### Community 157 - "columns_overlay.py"
Cohesion: 0.29
Nodes (4): column_position(), is_column_available(), shown_columns(), tray_columns()

### Community 158 - "QuickChoice"
Cohesion: 0.08
Nodes (4): QuickChoice, SelectBackground, SelectColorTheme, background_choices()

### Community 159 - "widgets/__init__.py"
Cohesion: 0.08
Nodes (8): StripChart, Scrollable, panel(), Builder, Builder, Builder, Panel, Builder

### Community 161 - "Attack"
Cohesion: 0.18
Nodes (3): Attack, PreAttack, toggle_IP_Forward

### Community 165 - "menu_bar.py"
Cohesion: 0.05
Nodes (15): ToggleBookmark, global_buttons(), icon_button(), bar_button_height(), CornerControls, draw_window_bar_line(), SquareButtons, _Strip (+7 more)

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

### Community 190 - "MetaStatus"
Cohesion: 0.16
Nodes (3): MetaStatus, NoticeContent, ToastCard

### Community 193 - ".authored_weights"
Cohesion: 0.33
Nodes (3): valid(), walk(), walk()

### Community 196 - "Cyber-ICS Training Platform"
Cohesion: 0.22
Nodes (6): graphify, Cyber-ICS Training Platform, Intended use, Prebuilt Windows exe, Repository layout, The game lives in [`game/`](game/)

### Community 208 - "walk"
Cohesion: 0.11
Nodes (6): visit(), drain_evenly(), is_split(), tidy(), panel_ids(), walk()

### Community 209 - "Quick Setup"
Cohesion: 0.29
Nodes (6): 1. Get the app, 2. Device Setup, 3a. Linux, 3b. Windows, 4. Launch it, Quick Setup

### Community 214 - "sys"
Cohesion: 0.05
Nodes (7): build_name(), main(), write_build_info(), write_readme(), BuildInfo, git(), local_ip()

### Community 219 - ".__init__"
Cohesion: 0.33
Nodes (3): frame_callback(), sprite(), sprite_enabled()

### Community 227 - "8. Workspace"
Cohesion: 0.33
Nodes (5): 8. Workspace, Do, Notice, Panels, Why

### Community 228 - "docking.py"
Cohesion: 0.16
Nodes (12): add_tab(), find(), from_tree(), split(), leaf(), move_panel(), new_id(), normalize() (+4 more)

### Community 229 - "important_buttons/__init__.py"
Cohesion: 0.03
Nodes (35): AbortAllNetworkActions, ImportantButton, open_in_browser(), ClearAllCapturedBufferData, ClearModbusAndModelData, ClearNetworkHosts, ClearPacketConsole, ConfigureThisWorkspace (+27 more)

### Community 232 - "1. Title Page"
Cohesion: 0.40
Nodes (4): 1. Title Page, Do, Notice, Why

### Community 234 - "defender_flag_panel/_builder.py"
Cohesion: 0.13
Nodes (6): FlagsForm, HVACFlagsForm, SubmarineFlagsForm, HVACKalmanToggleForm, KalmanToggleForm, SubmarineKalmanToggleForm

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

## Knowledge Gaps
- **108 isolated node(s):** `DOT11_SSID`, `WLAN_INTERFACE_INFO`, `WLAN_INTERFACE_INFO_LIST`, `WLAN_AVAILABLE_NETWORK`, `WLAN_AVAILABLE_NETWORK_LIST` (+103 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2192 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **193 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ContextManager` connect `ContextManager` to `Process`, `AnimationManager`, `confirm_dialog`, `geometry.py`, `VisualPalette`, `.reload_preferences`, `Wifi`, `.start_session`, `columns_overlay.py`, `widgets/__init__.py`, `filter_overlay.py`, `Style`, `ButtonModal`, `menu_bar.py`, `overlay.py`, `LocalizationManager`, `config_editor.py`, `screenshot.py`, `Preferences`, `PanelButton`, `Performance`, `style.py`, `Toasts`, `ButtonGroup`, `KeyBinds`, `InputManager`, `PageManager`, `open_favorite_page.py`, `ShiftWheel`, `docking.py`, `important_buttons/__init__.py`, `pyside6_qtcore`, `defender_flag_panel/_builder.py`, `.apply`, `Json`, `MetaPacket`, `SmoothWheel`, `Router`, `save_layout_as_default.py`?**
  _High betweenness centrality (0.242) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `ContextManager` (e.g. with `AnimationManager` and `ClickManager`) actually correct?**
  _`ContextManager` has 16 INFERRED edges - model-reasoned connections that need verification._
- **What connects `DOT11_SSID`, `WLAN_INTERFACE_INFO`, `WLAN_INTERFACE_INFO_LIST` to the rest of the system?**
  _108 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `.card` be split into smaller, more focused modules?**
  _Cohesion score 0.10317460317460317 - nodes in this community are weakly interconnected._
- **Why does `Style` connect `Style` to `.restyle`, `important_buttons/__init__.py`, `.theme_family`, `ButtonModal`, `menu_bar.py`, `pyside6_qtcore`, `Path`, `overlay.py`, `Overlay`, `open_favorite_page.py`, `ContextManager`, `._build_stylesheet`, `_DressedWidgets`, `.brush`, `style.py`, `SettingsSection`, `.start_session`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Style` (e.g. with `ContextManager` and `SettingsSection`) actually correct?**
  _`Style` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `Process` be split into smaller, more focused modules?**
  _Cohesion score 0.048131080389144903 - nodes in this community are weakly interconnected._