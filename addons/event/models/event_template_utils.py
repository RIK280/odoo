# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo.osv import expression


def filter_event_search_domain(env, domain):
    """Restrict template search to event.registration when context key is set.

    Returns a (possibly narrowed) domain, to be passed to ``super()._search()``.
    """
    if env.context.get('filter_template_on_event'):
        return expression.AND([[('model', '=', 'event.registration')], domain])
    return domain


def cleanup_event_schedulers(env, templates):
    """Remove event.mail / event.type.mail records referencing *templates*.

    Call from a template model's ``unlink`` after ``super().unlink()``.
    """
    domain = ('template_ref', 'in', [f"{t._name},{t.id}" for t in templates])
    env['event.mail'].sudo().search([domain]).unlink()
    env['event.type.mail'].sudo().search([domain]).unlink()
