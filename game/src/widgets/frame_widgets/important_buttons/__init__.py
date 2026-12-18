'''
Every important button, each the single source of truth for its label,
tooltip, and behavior - see ImportantButton. Place one with
MenuBar.add_important / TitleMenu.add_important, or add it to any layout.
'''
from ._base_button import (DEVELOPER_MARK, FILE_MARK, MODAL_MARK, PAGE_MARK, POPOUT_MARK, POPUP_MARK, WARNING_MARK,
                           ImportantButton, ToggleButton, developer_text)
from .button_group import ButtonGroup

# Help
from .show_help_message import OpenGuideIntro, ShowHelpMessage
from .open_lab_guides import OpenLabGuides

# Navigation
from .set_current_page_as_favorite import SetCurrentPageAsFavorite, ToggleBookmark
from .open_access_point_config_in_browser import OpenAccessPointConfigInBrowser
from .open_project_links import OpenProjectRepository, ReportAnIssue
from .go_back_to_previous_page import GoBackToPreviousPage
from .go_forward_to_next_page import GoForwardToNextPage
from .open_pause_menu import OpenPauseMenu
from .open_workspace_select import OpenWorkspaceSelect
from .open_title_page import OpenTitlePage
from .quit_application import QuitApplication
from .link_to_page import LinkToPage
from .open_favorite_page import OpenFavoritePage
from .open_settings_page import OpenSettingsPage
from .toggle_fullscreen import ToggleFullscreen

# Workspace
from .refresh_current_page import RefreshCurrentPage
from .clear_saved_workspace_inputs import ClearSavedWorkspaceInputs
from .reset_saved_workspace_layout import ResetSavedWorkspaceLayout
from .reset_current_page_to_defaults import ResetCurrentPageToDefaults
from .load_settings_preset_file import LoadSettingsPresetFile
from .checkbox_overlay.choose_shown_network_action_forms import ChooseShownNetworkActionForms
from .checkbox_overlay.choose_shown_modbus_table_forms import ChooseShownModbusTableForms
from .checkbox_overlay.choose_shown_defender_modbus_forms import ChooseShownDefenderModbusForms
from .checkbox_overlay.choose_shown_defender_flag_forms import ChooseShownDefenderFlagForms
from .packet_columns.choose_shown_packet_console_columns import ChooseShownPacketConsoleColumns

# Style
from .toggle_light_dark_mode import ToggleLightDarkMode
from .select_color_theme import SelectColorTheme
from .select_background import SelectBackground
from .save_toast_position_as_default import SaveToastPositionAsDefault
from .settings_overlays.edit_model_style import EditModelStyle
from .settings_overlays.edit_strip_chart_style import EditStripChartStyle

# Captures
from .load_pcap_into_packet_buffer import LoadPcapIntoPacketBuffer
from .load_mcap_into_packet_buffer import LoadMcapIntoPacketBuffer
from .stream_pcap_into_packet_buffer import StreamPcapIntoPacketBuffer
from .stream_mcap_into_packet_buffer import StreamMcapIntoPacketBuffer
from .save_current_packet_buffer_to_mcap import SaveCurrentPacketBufferToMcap
from .stream_incoming_packets_to_mcap import StreamIncomingPacketsToMcap
from .clear_packet_console import ClearPacketConsole
from .clear_modbus_and_model_data import ClearModbusAndModelData
from .clear_all_captured_buffer_data import ClearAllCapturedBufferData

# ModBus
from .edit_modbus_register_display.edit_modbus_register_display import EditModbusRegisterDisplay
from .settings_overlays.select_register_preset import SelectRegisterPreset

# Network graph
from .edit_network_hosts.edit_network_hosts import EditNetworkHosts
from .clear_network_hosts import ClearNetworkHosts

# Debug
from .delete_all_user_data import DeleteAllUserData
from .delete_all_workspace_saved_data import DeleteAllWorkspaceSavedData
from .open_workspace_editor import OpenWorkspaceEditor
from .open_material_editor import OpenMaterialEditor
from .configure_this_workspace import ConfigureThisWorkspace
from .save_layout_as_default import SaveLayoutShapeAsDefault, SaveLayoutWeightsAsDefault
from .packet_columns.save_columns_as_default import SavePacketColumnsAsDefault
from .settings_overlays.edit_workspace_availability import EditWorkspaceAvailability
from .toggle_debug_labels import ToggleDebugLabels

# Panel menu bars only
from .toggle_strip_chart_auto_fit import ToggleStripChartAutoFit
from .toggle_network_graph_ring_view import ToggleNetworkGraphRingView
from .abort_all_network_actions import AbortAllNetworkActions
from .zoom_buttons import ResetZoom, ZoomIn, ZoomOut
from .connect_to_home_network import ConnectToHomeNetwork
from .copy_screenshot import CopyScreenshot
from .pause_packet_console import PausePacketConsole
from .filter_packet_console.filter_packet_console import FilterPacketConsole

# The names a page config's "menu_bar" list uses - only the buttons that
# depend on the page (the menu bar's center, and its links in the pause
# menu). Where each one goes - its group and order - is
# MenuBar.MENU_BAR_GROUPS. The rest are on every page's menu bar by
# themselves (see MenuBar), so no config lists them.
MENU_BAR_BUTTONS: dict[str, type[ImportantButton]] = {
    # Links
    "ap_config_button": OpenAccessPointConfigInBrowser,
    # Workspace
    "clear_inputs_button": ClearSavedWorkspaceInputs,
    "reset_layout_button": ResetSavedWorkspaceLayout,
    "reset_button": ResetCurrentPageToDefaults,
    "preset_button": LoadSettingsPresetFile,
    "network_forms_button": ChooseShownNetworkActionForms,
    "modbus_forms_button": ChooseShownModbusTableForms,
    "defender_forms_button": ChooseShownDefenderModbusForms,
    "defender_flag_forms_button": ChooseShownDefenderFlagForms,
    "packet_columns_button": ChooseShownPacketConsoleColumns,
    # View
    "model_style_button": EditModelStyle,
    "strip_chart_style_button": EditStripChartStyle,
    # Captures
    "pcap_button": LoadPcapIntoPacketBuffer,
    "load_json_fast_button": LoadMcapIntoPacketBuffer,
    "stream_pcap_button": StreamPcapIntoPacketBuffer,
    "load_button": StreamMcapIntoPacketBuffer,
    "save_button": SaveCurrentPacketBufferToMcap,
    "stream_button": StreamIncomingPacketsToMcap,
    "clear_packet_console_button": ClearPacketConsole,
    "clear_modbus_button": ClearModbusAndModelData,
    "clear_all_button": ClearAllCapturedBufferData,
    # ModBus
    "registers_button": EditModbusRegisterDisplay,
    "register_preset_button": SelectRegisterPreset,
}

# The developer's tools, in the footer's DEV modal (see Footer.fill_developer) -
# only in developer mode, each only where it's available (see ImportantButton.is_available)
DEBUG_TOOLS: list[type[ImportantButton]] = [
    OpenWorkspaceEditor, ConfigureThisWorkspace,
    SaveLayoutShapeAsDefault, SaveLayoutWeightsAsDefault, SavePacketColumnsAsDefault, ToggleDebugLabels,
    DeleteAllWorkspaceSavedData, DeleteAllUserData,
]

# The names a title page config's {"action": ...} buttons use
TITLE_ACTIONS: dict[str, type[ImportantButton]] = {
    "back": GoBackToPreviousPage,
    "quit": QuitApplication,
    "resume": OpenFavoritePage,
    "open_ap_config": OpenAccessPointConfigInBrowser,
    "delete_user_data": DeleteAllUserData,
    "settings": OpenSettingsPage,
    "help": OpenGuideIntro,
}
