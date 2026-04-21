"""Tests for i2c_device with custom AMG8833 lambda logic."""


def test_i2c_device_read_register_from_lambda(generate_main):
    """Ensure i2c_device read_register can be used from interval lambda code."""
    main_cpp = generate_main(
        "tests/component_tests/i2c_device/test_amg8833_presence.yaml"
    )

    assert "amg_dev" in main_cpp
    assert "read_register(REG_PIXELS, raw, sizeof(raw))" in main_cpp
    assert 'id(amg_obecnosc).publish_state(false);' in main_cpp
