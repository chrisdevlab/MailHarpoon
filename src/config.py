"""Configurations that describe jobs and delivery targets."""
from dataclasses import dataclass, field
from typing import Iterable, Mapping, Sequence


@dataclass
class DeliveryTarget:
    name: str
    channel: str
    metadata: Mapping[str, str] = field(default_factory=dict)


@dataclass
class JobSpec:
    id: str
    schedule: str
    template: str
    recipients: Sequence[str]
    delivery: Sequence[DeliveryTarget] = field(default_factory=list)


@dataclass
class MailHarpoonConfig:
    manifest_path: str
    dry_run: bool = True
    extra_context: Mapping[str, str] = field(default_factory=dict)

    def validate(self) -> None:
        if not self.manifest_path:
            raise ValueError("manifest_path is required")
        if not isinstance(self.recipients(), Iterable):
            raise ValueError("Recipients must be iterable")

    def recipients(self) -> Iterable[str]:
        seen = set()
        for delivery in self.extra_context.get("delivery", []):
            address = delivery.get("address")
            if address and address not in seen:
                seen.add(address)
                yield address


__all__ = ["DeliveryTarget", "JobSpec", "MailHarpoonConfig"]
