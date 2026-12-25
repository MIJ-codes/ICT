SELECT Student.ID, Student.Roll, Name, Subject, Marks
FROM Student, Result
WHERE Student.ID = Result.ID;
