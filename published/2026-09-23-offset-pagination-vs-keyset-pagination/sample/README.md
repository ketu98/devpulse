# offset-pagination-vs-keyset-pagination

Offset pagination can jump to arbitrary pages but large offsets may require processing many skipped rows. Keyset pagination uses a stable ordering cursor; ordering solely by nonunique timestamps can skip records. The SQL Server POC verifies the same second page using a timestamp-plus-ID cursor, including tied timestamps. Neither technique guarantees a stable snapshot during arbitrary concurrent mutations; keyset also does not directly support random page jumps.

Run demo.sql in a single Microsoft SQL Server session (SSMS or sqlcmd -b). Only local temporary tables are used; THROW signals a failed check.
