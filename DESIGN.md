# Algorithm and pseudocode collection

These design notes describe the delivered implementation. Unit-specific scope and exceptions are stated below; diagrams are in `flowcharts/`.

## 1. Add student

1. Read student fields and normalize the roll number.
2. Reject a duplicate roll, blank required text, or invalid academic values.
3. Build the complete validated record; insert it only after every check passes.

![Add student flowchart](flowcharts/01_add_student.svg)

```text
PROCEDURE ADD_STUDENT
    READ inputs or select current collection
    IF Roll is unique and every field valid THEN
        INSERT THE COMPLETE STUDENT RECORD
    ELSE
        DISPLAY error, empty result, or cancellation
        KEEP original state unchanged
    END IF
    RETURN result / return to caller
END PROCEDURE
```

## 2. Search student

1. Read and normalize the roll number.
2. Look up the matching record.
3. Display the matching student or a clear not-found message.

![Search student flowchart](flowcharts/02_search_student.svg)

```text
PROCEDURE SEARCH_STUDENT
    READ inputs or select current collection
    IF Matching roll exists THEN
        DISPLAY THE MATCHING STUDENT
    ELSE
        DISPLAY error, empty result, or cancellation
        KEEP original state unchanged
    END IF
    RETURN result / return to caller
END PROCEDURE
```

## 3. Calculate average

1. Require at least one finite mark in the range 0 to 100.
2. Sum marks and divide by the number of subjects.
3. Return the unrounded average; round only when displaying.

![Calculate average flowchart](flowcharts/03_calculate_average.svg)

```text
PROCEDURE CALCULATE_AVERAGE
    READ inputs or select current collection
    IF At least one valid mark THEN
        AVERAGE = SUM(MARKS) / COUNT(MARKS)
    ELSE
        DISPLAY error, empty result, or cancellation
        KEEP original state unchanged
    END IF
    RETURN result / return to caller
END PROCEDURE
```

## 4. Calculate grade

1. Validate that the average is between 0 and 100.
2. Check thresholds in descending order: 90 A+, 80 A, 70 B, 60 C, 50 D, 40 E.
3. Use F below 40; display the resulting grade.

![Calculate grade flowchart](flowcharts/04_calculate_grade.svg)

```text
PROCEDURE CALCULATE_GRADE
    READ inputs or select current collection
    IF Average is valid (0 to 100) THEN
        APPLY DESCENDING THRESHOLDS AND DISPLAY GRADE
    ELSE
        DISPLAY error, empty result, or cancellation
        KEEP original state unchanged
    END IF
    RETURN result / return to caller
END PROCEDURE
```

## 5. Display records

1. Read the in-memory collection.
2. If empty, display an empty-record message.
3. Otherwise iterate through the records and display formatted academic summaries.

![Display records flowchart](flowcharts/05_display_records.svg)

```text
PROCEDURE DISPLAY_RECORDS
    READ inputs or select current collection
    IF Collection is nonempty THEN
        LOOP OVER RECORDS AND DISPLAY SUMMARIES
    ELSE
        DISPLAY error, empty result, or cancellation
        KEEP original state unchanged
    END IF
    RETURN result / return to caller
END PROCEDURE
```

## 6. Display menu

1. Print the numbered menu.
2. Read a choice; dispatch only supported operations.
3. Return to the menu after an operation; exit only on the exit option.

![Display menu flowchart](flowcharts/06_display_menu.svg)

```text
PROCEDURE DISPLAY_MENU
    READ inputs or select current collection
    IF Choice is a supported option THEN
        DISPATCH CHOICE AND RETURN TO MENU
    ELSE
        DISPLAY error, empty result, or cancellation
        KEEP original state unchanged
    END IF
    RETURN result / return to caller
END PROCEDURE
```

## 7. Exit system

1. Read the exit choice.
2. For persistent versions, ask whether to save dirty data, discard it, or cancel exit.
3. Close the loop only after the choice is resolved; Unit 1/2 intentionally discard memory.

![Exit system flowchart](flowcharts/07_exit_system.svg)

```text
PROCEDURE EXIT_SYSTEM
    READ inputs or select current collection
    IF Exit is confirmed / no pending changes THEN
        END THE APPLICATION LOOP
    ELSE
        DISPLAY error, empty result, or cancellation
        KEEP original state unchanged
    END IF
    RETURN result / return to caller
END PROCEDURE
```

## Exact numerical rules

```text
AVERAGE(marks):
    REQUIRE length(marks) > 0 AND each finite mark is between 0 and 100
    RETURN SUM(marks) / LENGTH(marks)

GRADE(average):
    IF average >= 90 RETURN A+
    ELSE IF average >= 80 RETURN A
    ELSE IF average >= 70 RETURN B
    ELSE IF average >= 60 RETURN C
    ELSE IF average >= 50 RETURN D
    ELSE IF average >= 40 RETURN E
    ELSE RETURN F

ATTENDANCE(present,total):
    REQUIRE integer counts AND 0 <= present <= total
    IF total = 0 RETURN UNKNOWN
    RETURN present / total * 100
```

The grade is based on the unrounded average. Persistent versions additionally report per-subject failures (undergraduate pass mark 40, postgraduate pass mark 50). Unknown attendance is never silently changed into zero.

This version is intentionally in-memory; there is no save/load behavior. Unit 1 has no delete/update operations. Unit 2 supports all fields through its validated API; its console offers name updates as the introductory update interaction.
