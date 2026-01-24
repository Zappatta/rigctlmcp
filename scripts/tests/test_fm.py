#!/usr/bin/env python3
"""
Test FM station tuning.
"""

from rigctl_client import RigctlClient


def test_fm_tuning():
    """Test tuning to FM broadcast frequencies."""

    print("Testing FM broadcast tuning...")
    print("=" * 60)

    host = "host.docker.internal"  # For Docker
    # host = "localhost"  # For local
    port = 4532

    client = RigctlClient(host=host, port=port)

    if not client.connect():
        print("❌ Failed to connect to rigctl")
        return False

    print(f"✓ Connected to {host}:{port}")

    try:
        # Test tuning to several FM stations
        fm_stations = [
            (88.0, "88.0 FM"),
            (98.5, "98.5 FM"),
            (101.1, "101.1 FM"),
            (107.9, "107.9 FM"),
        ]

        for freq_mhz, name in fm_stations:
            freq_hz = int(freq_mhz * 1e6)

            print(f"\nTuning to {name}...")
            if client.set_frequency(freq_hz):
                # Verify
                actual = client.get_frequency()
                if actual == freq_hz:
                    print(f"   ✓ Tuned to {actual/1e6:.1f} MHz")
                else:
                    print(f"   ⚠ Expected {freq_mhz} MHz, got {actual/1e6:.3f} MHz")
            else:
                print(f"   ❌ Failed to tune")

        # Set WFM mode
        print("\nSetting WFM mode for FM broadcast...")
        if client.set_mode("WFM", 200000):
            print("   ✓ Set to WFM, 200kHz bandwidth")
        else:
            print("   ⚠ Mode setting may have failed")

        print("\n" + "=" * 60)
        print("✓ FM tuning test completed")
        print("=" * 60)

        return True

    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        client.disconnect()


if __name__ == "__main__":
    success = test_fm_tuning()
    exit(0 if success else 1)
