# Concurrent work

Assign distinct outputs, tracks and ID prefixes. List producer, consumer, evidence link and acceptance condition for each dependency. Track owners update their own records. Coordinate a single writer for shared documents and recheck local changes before editing. When another writer is busy queue the exact update in the track record and flag pending synchronisation. Do not claim closure until reconciled. Recheck IDs immediately before allocation. Keep unrelated work running if a dependency blocks one track.
