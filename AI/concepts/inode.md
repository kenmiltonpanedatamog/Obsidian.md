# Inode

An **inode** (index node) is a Unix filesystem metadata record in a linear table (`i-list`), indexed by an `i-number`, separating a file's permissions and block pointers from its directory names.

- Stores owner, protection bits, size, modification time, [[hard link]] count, file-type flags, and direct/indirect block addresses.
- Decouples directory traversal from storage layout, enabling multiple filenames per file and rapid linear consistency checks.
- In [[the unix time-sharing system - dennis ritchie and ken thompson (1974)]], 8 block pointers (512-byte blocks) supported 4 KB direct files and 1 MB single-indirect files.

Related: [[hard link]], [[everything is a file]], [[buffer cache]], [[the unix time-sharing system - dennis ritchie and ken thompson (1974)]]
Sources: [Cambridge](https://www.cam.ac.uk), [Wikipedia](https://en.wikipedia.org)
