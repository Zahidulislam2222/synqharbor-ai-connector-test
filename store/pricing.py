"""Order pricing; implemented through an approved SynqHarbor delivery."""

from store.discounts import apply_discount


def quote(value):
    subtotal_cents = sum(item['cents'] * item['quantity'] for item in value['items'])
    total_cents = apply_discount(subtotal_cents, value['discount'])
    return {'subtotal_cents': subtotal_cents, 'total_cents': total_cents}