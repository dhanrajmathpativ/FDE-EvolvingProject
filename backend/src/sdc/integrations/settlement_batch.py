"""Settlement Core has no API: flat file in at the 18:00 IST cut-off, response file back by 20:00.

Increment 3.4: write the batch file to S3, read the response from the mock core, test the round
trip. Only approved proposals may ever reach the batch file (unapproved writes = 0).
"""

from sdc.domain.models import Proposal


def write_batch(proposals: list[Proposal]) -> str:
    """Write approved proposals to the batch drop folder; return the file key."""
    raise NotImplementedError("Sprint 3, increment 3.4")
