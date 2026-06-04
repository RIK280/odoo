# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, models

from odoo.addons.event.models.event_template_utils import (
    cleanup_event_schedulers,
    filter_event_search_domain,
)


class MailTemplate(models.Model):
    _inherit = 'mail.template'

    @api.model
    def _search(self, domain, *args, **kwargs):
        """Context-based hack to filter reference field in a m2o search box to emulate a domain the ORM currently does not support.

        As we can not specify a domain on a reference field, we added a context
        key `filter_template_on_event` on the template reference field. If this
        key is set, we add our domain in the `domain` in the `_search`
        method to filtrate the mail templates.
        """
        return super()._search(filter_event_search_domain(self.env, domain), *args, **kwargs)

    def unlink(self):
        res = super().unlink()
        cleanup_event_schedulers(self.env, self)
        return res
