-- @setup: exam
SELECT student_info.Roll, Name,
       Subject, Marks
FROM student_info, result
WHERE student_info.Roll = result.Roll
  AND student_info.Roll = 1;
