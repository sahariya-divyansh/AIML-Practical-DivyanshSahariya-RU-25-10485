% Name      : Divyansh Sahariya
% ERP ID    : RU-25-10485
% Unit      : 1 - Introduction to AI and Intelligent Agents
% Practical : 5 - Student Performance Analysis using rules
% Run       : swipl -g main -t halt Unit_1/Practical_05_student_performance.pl

% ---------- FACTS ----------
% marks(Student, Subject, MarksOutOf100)
marks(divyansh, ai, 88).   marks(divyansh, dbms, 81).  marks(divyansh, math, 90).
marks(aarav,    ai, 62).   marks(aarav,    dbms, 58).  marks(aarav,    math, 71).
marks(priya,    ai, 93).   marks(priya,    dbms, 95).  marks(priya,    math, 89).
marks(rohan,    ai, 35).   marks(rohan,    dbms, 48).  marks(rohan,    math, 52).
marks(sneha,    ai, 75).   marks(sneha,    dbms, 75).  marks(sneha,    math, 75).
marks(kabir,    ai, 90).   marks(kabir,    dbms, 92).  marks(kabir,    math, 30).

pass_mark(40).
topper_mark(75).

% ---------- RULES ----------
student(S) :- setof(X, Sub^M^marks(X, Sub, M), L), member(S, L).

average(S, Avg) :-
    findall(M, marks(S, _, M), Ms),
    sum_list(Ms, Total),
    length(Ms, N),
    N > 0,
    Avg is Total / N.

failed_subject(S, Sub) :-
    marks(S, Sub, M),
    pass_mark(P),
    M < P.

% Rule 1: IF any subject is below the pass mark THEN fail
category(S, fail) :-
    student(S),
    once(failed_subject(S, _)).
% Rule 2: IF no subject is failed AND the average is 75 or more THEN topper
category(S, topper) :-
    student(S),
    \+ failed_subject(S, _),
    average(S, A), topper_mark(T), A >= T.
% Rule 3: IF no subject is failed AND the average is below 75 THEN average
category(S, average) :-
    student(S),
    \+ failed_subject(S, _),
    average(S, A), topper_mark(T), A < T.

% The class topper is the student with the best average among the toppers.
class_topper(S) :-
    category(S, topper),
    average(S, A),
    \+ ( category(O, topper), average(O, B), B > A ).

main :-
    format('~w~t~12|~w~t~22|~w~n', ['Student', 'Average', 'Category']),
    forall(( student(S), category(S, C), average(S, A) ),
           format('~w~t~12|~2f~t~22|~w~n', [S, A, C])),
    nl,
    forall(member(C, [topper, average, fail]),
           ( findall(S, category(S, C), L), format('~w: ~w~n', [C, L]) )),
    nl, writeln('Reason for failing:'),
    forall(failed_subject(S, Sub),
           ( marks(S, Sub, M), format('  ~w scored ~w in ~w~n', [S, M, Sub]) )),
    class_topper(Best),
    format('Class topper: ~w~n', [Best]).
