-- @show: Student
BEGIN;
UPDATE Student SET Class = 7
WHERE ID = 6005;
SAVEPOINT before_delete;
DELETE FROM Student WHERE ID = 6005;
ROLLBACK TO before_delete;
COMMIT;
