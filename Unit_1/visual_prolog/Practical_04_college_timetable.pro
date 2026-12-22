/* Name      : Divyansh Sahariya
   ERP ID    : RU-25-10485
   Practical : 4 - College Timetable Knowledge Base
   Written for Visual Prolog 5.x (run with Project > Test Goal) */

domains
    code, teacher, room, day, section = symbol
    title = string
    hour = integer

predicates
    nondeterm subject(code, title)
    nondeterm faculty(teacher, code)
    nondeterm lecture(day, hour, section, code, room)
    nondeterm teaches_at(teacher, day, hour, section, room)

clauses
    subject(ai, "Artificial Intelligence").
    subject(dbms, "Database Systems").
    subject(os, "Operating Systems").
    subject(math, "Discrete Mathematics").

    faculty(dr_sharma, ai).
    faculty(dr_mehta, dbms).
    faculty(dr_verma, os).
    faculty(dr_gupta, math).

    lecture(monday, 9, cse_a, ai, r101).
    lecture(monday, 10, cse_a, dbms, r101).
    lecture(monday, 9, cse_b, os, r102).
    lecture(tuesday, 9, cse_a, math, r102).
    lecture(tuesday, 11, cse_b, ai, lab1).
    lecture(wednesday, 10, cse_a, os, r101).
    lecture(wednesday, 10, cse_b, dbms, lab1).
    lecture(thursday, 9, cse_b, math, r101).
    lecture(friday, 11, cse_a, ai, lab1).

    teaches_at(Teacher, Day, Hour, Section, Room) :-
        faculty(Teacher, Code),
        lecture(Day, Hour, Section, Code, Room).

goal
    teaches_at(dr_sharma, Day, Hour, Section, Room).

/* Other goals to try, one at a time:
     faculty(Teacher, ai).
     lecture(monday, Hour, cse_a, Code, Room).
     lecture(Day, Hour, Section, Code, lab1).   */
