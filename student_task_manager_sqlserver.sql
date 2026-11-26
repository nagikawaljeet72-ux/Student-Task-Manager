IF DB_ID(N'PYPROJECT') IS NULL
BEGIN
    CREATE DATABASE [PYPROJECT];
END;
GO

USE [PYPROJECT];
GO

IF OBJECT_ID(N'dbo.tasks', N'U') IS NULL
BEGIN
    CREATE TABLE dbo.tasks (
        id INT IDENTITY(1,1) NOT NULL PRIMARY KEY,
        title NVARCHAR(100) NULL,
        description NVARCHAR(MAX) NULL,
        deadline DATE NULL,
        priority NVARCHAR(10) NULL,
        status NVARCHAR(20) NULL
    );
END;
GO

SET IDENTITY_INSERT dbo.tasks ON;

INSERT INTO dbo.tasks (id, title, description, deadline, priority, status)
SELECT sample.id, sample.title, sample.description, sample.deadline, sample.priority, sample.status
FROM (VALUES
    (1, N'Math Assignment', N'Complete exercises from chapter 5', CONVERT(date, '2025-10-25', 23), N'High', N'Completed'),
    (2, N'Science Project', N'Prepare volcano model', CONVERT(date, '2025-10-28', 23), N'Medium', N'Completed'),
    (3, N'History Essay', N'Write essay on World War II', CONVERT(date, '2025-10-30', 23), N'High', N'Pending'),
    (4, N'python project', N'presentation', CONVERT(date, '2025-11-05', 23), N'High', N'Completed'),
    (5, N'Labfat', N'practicals', CONVERT(date, '2025-11-10', 23), N'High', N'Pending')
) AS sample (id, title, description, deadline, priority, status)
WHERE NOT EXISTS (
    SELECT 1
    FROM dbo.tasks AS existing
    WHERE existing.id = sample.id
);

SET IDENTITY_INSERT dbo.tasks OFF;
GO
