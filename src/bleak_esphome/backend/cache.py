"""Bluetooth cache for esphome."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from lru import LRU  # pylint: disable=no-name-in-module

if TYPE_CHECKING:
    from collections.abc import MutableMapping

    from bleak.backends.service import BleakGATTServiceCollection

MAX_CACHED_SERVICES = 128

# A public and a random address can share the same 48 bits while belonging to
# different peripherals, so entries are keyed by address and address type.
_CacheKey = tuple[int, int]


@dataclass(slots=True)
class ESPHomeBluetoothCache:
    """Shared cache between all ESPHome bluetooth devices."""

    _gatt_services_cache: MutableMapping[_CacheKey, BleakGATTServiceCollection] = field(
        default_factory=lambda: LRU(MAX_CACHED_SERVICES)
    )
    _gatt_mtu_cache: MutableMapping[_CacheKey, int] = field(
        default_factory=lambda: LRU(MAX_CACHED_SERVICES)
    )

    def get_gatt_services_cache(
        self, address: int, address_type: int
    ) -> BleakGATTServiceCollection | None:
        """Get the BleakGATTServiceCollection for the given address and type."""
        return self._gatt_services_cache.get((address, address_type))

    def set_gatt_services_cache(
        self, address: int, address_type: int, services: BleakGATTServiceCollection
    ) -> None:
        """Set the BleakGATTServiceCollection for the given address and type."""
        self._gatt_services_cache[(address, address_type)] = services

    def clear_gatt_services_cache(self, address: int, address_type: int) -> None:
        """Clear the BleakGATTServiceCollection for the given address and type."""
        self._gatt_services_cache.pop((address, address_type), None)

    def get_gatt_mtu_cache(self, address: int, address_type: int) -> int | None:
        """Get the mtu cache for the given address and type."""
        return self._gatt_mtu_cache.get((address, address_type))

    def set_gatt_mtu_cache(self, address: int, address_type: int, mtu: int) -> None:
        """Set the mtu cache for the given address and type."""
        self._gatt_mtu_cache[(address, address_type)] = mtu

    def clear_gatt_mtu_cache(self, address: int, address_type: int) -> None:
        """Clear the mtu cache for the given address and type."""
        self._gatt_mtu_cache.pop((address, address_type), None)
