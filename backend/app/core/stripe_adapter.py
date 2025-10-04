"""Stripe adapter implementing the adapter pattern."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import stripe

from app.core.config import Settings


@dataclass
class StripeAdapter:
    """Lightweight wrapper around the Stripe SDK to decouple business logic."""

    settings: Settings

    def __post_init__(self) -> None:
        stripe.api_key = self.settings.stripe_secret_key.get_secret_value()

    def create_customer(self, *, email: str, name: str | None = None, metadata: dict[str, Any] | None = None) -> stripe.Customer:
        return stripe.Customer.create(email=email, name=name, metadata=metadata or {})

    def retrieve_customer(self, customer_id: str) -> stripe.Customer:
        return stripe.Customer.retrieve(customer_id)

    def create_product(self, *, name: str, description: str | None = None, metadata: dict[str, Any] | None = None) -> stripe.Product:
        return stripe.Product.create(name=name, description=description, metadata=metadata or {})

    def update_product(self, product_id: str, **kwargs: Any) -> stripe.Product:
        return stripe.Product.modify(product_id, **kwargs)

    def create_price(
        self,
        *,
        product_id: str,
        unit_amount: int,
        currency: str,
        recurring_interval: str,
        metadata: dict[str, Any] | None = None,
    ) -> stripe.Price:
        return stripe.Price.create(
            product=product_id,
            unit_amount=unit_amount,
            currency=currency,
            recurring={"interval": recurring_interval},
            metadata=metadata or {},
        )

    def retrieve_price(self, price_id: str) -> stripe.Price:
        return stripe.Price.retrieve(price_id)

    def create_checkout_session(
        self,
        *,
        customer_id: str,
        price_id: str,
        success_url: str,
        cancel_url: str,
        metadata: dict[str, Any] | None = None,
    ) -> stripe.checkout.Session:
        return stripe.checkout.Session.create(
            mode="subscription",
            customer=customer_id,
            line_items=[{"price": price_id, "quantity": 1}],
            success_url=success_url,
            cancel_url=cancel_url,
            metadata=metadata or {},
        )

    def create_billing_portal_session(self, *, customer_id: str, return_url: str) -> stripe.billing_portal.Session:
        return stripe.billing_portal.Session.create(customer=customer_id, return_url=return_url)

    def update_subscription(self, subscription_id: str, **kwargs: Any) -> stripe.Subscription:
        return stripe.Subscription.modify(subscription_id, **kwargs)

    def cancel_subscription(self, subscription_id: str, *, invoice_now: bool = False, prorate: bool = True) -> stripe.Subscription:
        return stripe.Subscription.delete(subscription_id, invoice_now=invoice_now, prorate=prorate)

    def pause_subscription(self, subscription_id: str) -> stripe.Subscription:
        return stripe.Subscription.modify(subscription_id, pause_collection={"behavior": "mark_uncollectible"})

    def resume_subscription(self, subscription_id: str) -> stripe.Subscription:
        return stripe.Subscription.modify(subscription_id, pause_collection="")

    def retrieve_subscription(self, subscription_id: str) -> stripe.Subscription:
        return stripe.Subscription.retrieve(subscription_id)

    def verify_webhook_signature(self, payload: str, signature: str) -> stripe.Event:
        webhook_secret = self.settings.stripe_webhook_secret.get_secret_value()
        return stripe.Webhook.construct_event(payload=payload, sig_header=signature, secret=webhook_secret)
