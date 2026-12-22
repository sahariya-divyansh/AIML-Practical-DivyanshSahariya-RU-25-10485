/* Name      : Divyansh Sahariya
   ERP ID    : RU-25-10485
   Practical : 1 - Student-Course Knowledge Base
   Written for Visual Prolog 5.x (run with Project > Test Goal) */

domains
    name, branch, code, teacher = symbol
    title = string
    semester = integer

predicates
    nondeterm student(name, branch, semester)
    nondeterm course(code, title, teacher)
    nondeterm enrolled(name, code)
    nondeterm teaches(teacher, name)
    nondeterm classmates(name, name)

clauses
    student(divyansh, cse, 3).
    student(aarav, cse, 3).
    student(priya, ece, 5).
    student(rohan, me, 3).
    student(sneha, cse, 5).

    course(ai, "Introduction to AI and ML", dr_sharma).
    course(dbms, "Database Systems", dr_mehta).
    course(dsa, "Data Structures", dr_verma).
    course(net, "Computer Networks", dr_sharma).

    enrolled(divyansh, ai).
    enrolled(divyansh, dsa).
    enrolled(aarav, ai).
    enrolled(aarav, dbms).
    enrolled(priya, net).
    enrolled(rohan, dsa).
    enrolled(sneha, ai).
    enrolled(sneha, dbms).

    teaches(Teacher, Student) :-
        course(Code, _, Teacher),
        enrolled(Student, Code).

    classmates(X, Y) :-
        enrolled(X, Course),
        enrolled(Y, Course),
        X <> Y.

goal
    enrolled(Student, ai).

/* Other goals to try, one at a time:
     enrolled(divyansh, Course).
     teaches(dr_sharma, Student).
     classmates(divyansh, Who).      */
