"""Versioned classic BPF policy for the Ubuntu x86-64 J02 runner."""

import errno
import fcntl
import platform
import struct
import sys


# Linux UAPI values for Python builds which omit the symbolic constants.
ADD_SEALS = getattr(fcntl, "F_ADD_SEALS", 1033)
GET_SEALS = getattr(fcntl, "F_GET_SEALS", 1034)
SEALS = 0x000F  # seal the seal set, disallow shrinking, growing and writing


def policy():
    if platform.machine() != "x86_64" or sys.byteorder != "little":
        raise RuntimeError("unsupported seccomp architecture")
    # seccomp_data offsets: syscall number 0, audit architecture 4, arg0 low word 16.
    # Reject alternate (including x32) ABIs and io_uring, which could create
    # sockets outside the synchronous socket syscall.
    deny = 0x00050000 | errno.EPERM
    return b"".join(struct.pack("<HBBI", *instruction) for instruction in (
        (0x20, 0, 0, 4),
        (0x15, 1, 0, 0xC000003E),
        (0x06, 0, 0, 0x80000000),
        (0x20, 0, 0, 0),
        (0x35, 0, 1, 0x40000000),
        (0x06, 0, 0, deny),
        (0x35, 0, 2, 425),
        (0x25, 1, 0, 427),
        (0x06, 0, 0, deny),
        (0x15, 0, 4, 41),
        (0x20, 0, 0, 16),
        (0x15, 1, 0, 2),
        (0x15, 0, 1, 10),
        (0x06, 0, 0, deny),
        (0x06, 0, 0, 0x7FFF0000),
    ))
