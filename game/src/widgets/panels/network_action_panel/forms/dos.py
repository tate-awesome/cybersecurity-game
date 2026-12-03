from PySide6.QtWidgets import QWidget
from .....app_core import Context
from .....network.hardware import Denier
from ...base_form import BaseForm


class DosForm(BaseForm):
    def __init__(self, master: QWidget, context: Context):

        super().__init__(master, context, key="dos", flat=True)
        self.process = self.get_process(Denier)

        self.add_header()

        labels = self.context.labels
        label1, entry1 = self.add_labeled_entry(labels.get("network_action_forms_dos_target_1"))
        label2, entry2 = self.add_labeled_entry(labels.get("network_action_forms_dos_target_2"))
        self.add_process_row(lambda: self.process.start([entry1.text(), entry2.text()]), self.process.stop,
                             self.process.is_running, lock_entries=True)
