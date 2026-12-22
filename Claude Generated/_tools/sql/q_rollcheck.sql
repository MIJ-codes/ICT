SELECT Student.ID, Student.Roll, Result.Roll, Subject
FROM Student, Result
WHERE Student.ID = Result.ID AND Student.Roll <> Result.Roll;
