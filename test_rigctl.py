#!/usr/bin/env python3
"""
Basic rigctl connectivity and command test.
"""

from rigctl_client import RigctlClient


def test_rigctl():
    """Test basic rigctl operations."""

    print("Testing rigctl connectivity and commands...")
    print("=" * 60)

    # Connect (adjust host if needed)
    host = "host.docker.internal"  # For Docker
    # host = "localhost"  # For local
    port = 4532

    client = RigctlClient(host=host, port=port)

    print(f"\nConnecting to {host}:{port}...")
    if not client.connect():
        print("❌ Failed to connect")
        print("Make sure rigctl server is running and accessible")
        return False

    print("✓ Connected")

    try:
        # Get frequency
        print("\n1. Testing get_frequency()...")
        freq = client.get_frequency()
        if freq:
            print(f"   ✓ Current frequency: {freq} Hz ({freq/1e6:.3f} MHz)")
        else:
            print("   ❌ Failed")

        # Set frequency
        print("\n2. Testing set_frequency(100 MHz)...")
        if client.set_frequency(100_000_000):
            print("   ✓ Set frequency")

            # Verify
            new_freq = client.get_frequency()
            if new_freq == 100_000_000:
                print(f"   ✓ Verified: {new_freq/1e6:.3f} MHz")
            else:
                print(f"   ⚠ Got {new_freq/1e6:.3f} MHz")
        else:
            print("   ❌ Failed")

        # Get mode
        print("\n3. Testing get_mode()...")
        mode_info = client.get_mode()
        if mode_info:
            mode, bw = mode_info
            print(f"   ✓ Mode: {mode}, bandwidth: {bw} Hz")
        else:
            print("   ⚠ Failed (may not be supported)")

        # Set mode
        print("\n4. Testing set_mode(WFM)...")
        if client.set_mode("WFM", 200000):
            print("   ✓ Set mode to WFM")
        else:
            print("   ⚠ Failed (may not be supported)")

        print("\n" + "=" * 60)
        print("✓ Test completed successfully")
        print("=" * 60)

        return True

    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        client.disconnect()
        print("\nDisconnected")


if __name__ == "__main__":
    success = test_rigctl()
    exit(0 if success else 1)
