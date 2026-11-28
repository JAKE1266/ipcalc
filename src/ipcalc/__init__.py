"""ipcalc —— 零依赖的子网计算器(标准库 ipaddress)。

::

    from ipcalc import network_info, split_network

    network_info("192.168.1.0/24")
"""

from ipcalc.core.network import contains, network_info, split_network

__version__ = "1.0.0"

__all__ = ["contains", "network_info", "split_network", "__version__"]
