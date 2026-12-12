# pylint: disable=protected-access
"""TLS regression checks for the current Geoportal HTTPS connection."""

import ssl

from custom_components.gas_station_spain.gas_station_spain_api import gas_station as api


def test_geoportal_client_keeps_default_tls_cipher_policy():
    """Geoportal no longer requires the RSA-only Ministry compatibility hack."""
    normal = ssl.create_default_context()
    actual = api._build_ssl_context()
    assert actual.verify_mode == ssl.CERT_REQUIRED
    assert actual.check_hostname
    assert actual.minimum_version == normal.minimum_version
    assert actual.security_level == normal.security_level
    assert {cipher["name"] for cipher in normal.get_ciphers()} == {
        cipher["name"] for cipher in actual.get_ciphers()
    }
