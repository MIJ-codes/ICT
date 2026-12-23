-- @setup: college
-- @show: Students_Information
UPDATE Students_Information
SET Tuition_Fees = Tuition_Fees + 500
WHERE "Group" = 'Science';
