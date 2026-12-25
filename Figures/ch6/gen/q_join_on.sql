SELECT Student.ID, Name, Subject, Marks
FROM Student INNER JOIN Result
     ON Student.ID = Result.ID
WHERE Marks >= 75;
