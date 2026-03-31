from odoo import models, fields, api
from datetime import timedelta

class ProjectTask(models.Model):
    _inherit = "project.task"

    is_client_meeting = fields.Boolean(string="Client Meeting")

    def write(self, vals):
        res = super().write(vals)

        for task in self:
            # تحقق إذا تغيرت stage
            if 'stage_id' in vals:
                stage = self.env['project.task.type'].browse(vals['stage_id'])

                # إذا الحالة Done
                if stage.name.lower() == 'done' and task.is_client_meeting:

                    # إنشاء مهمة جديدة (Follow-up)
                    self.env['project.task'].create({
                        'name': f"Follow-up: {task.name}",
                        'user_ids': [(6, 0, task.user_ids.ids)],
                        'project_id': task.project_id.id,
                        'date_deadline': fields.Date.today() + timedelta(days=3),
                        'description': "Auto-created follow-up task",
                    })

        return res