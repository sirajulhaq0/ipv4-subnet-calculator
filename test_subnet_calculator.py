from subnet_calculator import subnet_info


def test_slash24():
    info = subnet_info("192.168.1.10/24")
    assert info["network"] == "192.168.1.0"
    assert info["broadcast"] == "192.168.1.255"
    assert info["usable_hosts"] == 254
    assert info["first_host"] == "192.168.1.1"
    assert info["last_host"] == "192.168.1.254"


def test_slash30():
    info = subnet_info("10.0.0.1/30")
    assert info["network"] == "10.0.0.0"
    assert info["usable_hosts"] == 2
