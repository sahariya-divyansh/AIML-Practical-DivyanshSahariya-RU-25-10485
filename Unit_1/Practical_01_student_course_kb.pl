% Name      : Divyansh Sahariya
% ERP ID    : RU-25-10485
% Unit      : 1 - Introduction to AI and Intelligent Agents
% Practical : 1 - Student-Course Knowledge Base
% Run       : swipl -g main -t halt Unit_1/Practical_01_student_course_kb.pl

% The four parts of a Visual Prolog program and where they appear here:
%   Domains    -> SWI-Prolog has no type section, so the argument types are
%                 written in the comments beside each predicate
%   Predicates -> student/3, course/3, enrolled/2, likes/2 and the rules
%   Clauses    -> the facts and rules below
%   Goals      -> the queries inside main/0
% The same program in Visual Prolog syntax is in visual_prolog/.

% ---------- FACTS ----------
% student(Name:symbol, Branch:symbol, Semester:integer)
student(divyansh, cse, 3).
student(aarav, cse, 3).
student(priya, ece, 5).
student(rohan, me, 3).
student(sneha, cse, 5).

% course(Code:symbol, Title:string, Teacher:symbol)
course(ai,   'Introduction to AI and ML', dr_sharma).
course(dbms, 'Database Systems',          dr_mehta).
course(dsa,  'Data Structures',           dr_verma).
course(net,  'Computer Networks',         dr_sharma).

% enrolled(Student:symbol, Course:symbol)
enrolled(divyansh, ai).
enrolled(divyansh, dsa).
enrolled(aarav, ai).
enrolled(aarav, dbms).
enrolled(priya, net).
enrolled(rohan, dsa).
enrolled(sneha, ai).
enrolled(sneha, dbms).

% likes(Student:symbol, Course:symbol)
likes(divyansh, ai).
likes(aarav, dbms).
likes(priya, ai).
likes(sneha, ai).

% ---------- RULES ----------
% A teacher teaches a student if the student is enrolled in the teacher's course.
teaches(Teacher, Student) :-
    course(Code, _, Teacher),
    enrolled(Student, Code).

% Two different students are classmates if they share a course.
classmates(X, Y) :-
    enrolled(X, Course),
    enrolled(Y, Course),
    X \= Y.

% A student is happy in a course that he/she both likes and is enrolled in.
happy_in(Student, Course) :-
    enrolled(Student, Course),
    likes(Student, Course).

% ---------- GOALS ----------
main :-
    writeln('Goal 1: Is divyansh enrolled in ai?'),
    ( enrolled(divyansh, ai) -> writeln('  yes') ; writeln('  no') ),
    writeln('Goal 2: Is rohan enrolled in ai?'),
    ( enrolled(rohan, ai) -> writeln('  yes') ; writeln('  no') ),
    writeln('Goal 3: Who is enrolled in ai?'),
    forall(enrolled(S, ai), format('  ~w~n', [S])),
    writeln('Goal 4: Which courses has divyansh taken?'),
    forall(( enrolled(divyansh, C), course(C, Title, T) ),
           format('  ~w - ~w (~w)~n', [C, Title, T])),
    writeln('Goal 5: Whom does dr_sharma teach?'),
    setof(St, teaches(dr_sharma, St), Taught),
    format('  ~w~n', [Taught]),
    writeln('Goal 6: Who are the classmates of divyansh?'),
    setof(M, classmates(divyansh, M), Mates),
    format('  ~w~n', [Mates]),
    writeln('Goal 7: Which students like a course they are enrolled in?'),
    forall(happy_in(P, Q), format('  ~w likes ~w~n', [P, Q])).
