"""Discount helper; implemented through an approved SynqHarbor delivery."""


def apply_discount(cents, percent):
    return cents * (100 - percent) // 100