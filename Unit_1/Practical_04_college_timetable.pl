% Name      : Divyansh Sahariya
% ERP ID    : RU-25-10485
% Unit      : 1 - Introduction to AI and Intelligent Agents
% Practical : 4 - College Timetable Knowledge Base
% Run       : swipl -g main -t halt Unit_1/Practical_04_college_timetable.pl

% The same program in Visual Prolog syntax is in visual_prolog/.

% ---------- FACTS ----------
% subject(Code, Title)
subject(ai,   'Artificial Intelligence').
subject(dbms, 'Database Systems').
subject(os,   'Operating Systems').
subject(math, 'Discrete Mathematics').

% faculty(Name, SubjectCode)
faculty(dr_sharma, ai).
faculty(dr_mehta,  dbms).
faculty(dr_verma,  os).
faculty(dr_gupta,  math).

% room(Room, Type, Capacity)
room(r101, lecture_hall, 60).
room(r102, lecture_hall, 40).
room(lab1, computer_lab, 30).

% class(Day, StartHour, Section, SubjectCode, Room)   24-hour clock
class(monday,     9, cse_a, ai,   r101).
class(monday,    10, cse_a, dbms, r101).
class(monday,     9, cse_b, os,   r102).
class(tuesday,    9, cse_a, math, r102).
class(tuesday,   11, cse_b, ai,   lab1).
class(wednesday, 10, cse_a, os,   r101).
class(wednesday, 10, cse_b, dbms, lab1).
class(thursday,   9, cse_b, math, r101).
class(friday,    11, cse_a, ai,   lab1).

% ---------- RULES ----------
teaches_at(Faculty, Day, Hour, Section, Room) :-
    faculty(Faculty, Subject),
    class(Day, Hour, Section, Subject, Room).

room_busy(Room, Day, Hour) :- class(Day, Hour, _, _, Room).

room_free(Room, Day, Hour) :-
    room(Room, _, _),
    \+ room_busy(Room, Day, Hour).

% A clash is one room, or one teacher, needed by two sections at the same time.
clash(room, Room, Day, Hour) :-
    class(Day, Hour, S1, _, Room),
    class(Day, Hour, S2, _, Room),
    S1 @< S2.
clash(faculty, F, Day, Hour) :-
    teaches_at(F, Day, Hour, S1, _),
    teaches_at(F, Day, Hour, S2, _),
    S1 @< S2.

% ---------- QUERIES ----------
main :-
    writeln('Q1. Who teaches Artificial Intelligence?'),
    forall(( subject(C, 'Artificial Intelligence'), faculty(F, C) ),
           format('  ~w~n', [F])),
    writeln('Q2. When and where does dr_sharma teach?'),
    forall(teaches_at(dr_sharma, D, H, S, R),
           format('  ~w ~w:00  section ~w  room ~w~n', [D, H, S, R])),
    writeln('Q3. What is the Monday timetable of cse_a?'),
    forall(( class(monday, H3, cse_a, C3, R3), subject(C3, T3) ),
           format('  ~w:00  ~w  room ~w~n', [H3, T3, R3])),
    writeln('Q4. Which classes are held in lab1?'),
    forall(( class(D4, H4, S4, C4, lab1), subject(C4, T4) ),
           format('  ~w ~w:00  ~w  (~w)~n', [D4, H4, T4, S4])),
    writeln('Q5. Which rooms are free on wednesday at 10:00?'),
    forall(room_free(R5, wednesday, 10), format('  ~w~n', [R5])),
    writeln('Q6. Is there any clash in the timetable?'),
    (   clash(Type, Who, D6, H6)
    ->  format('  yes, ~w ~w on ~w at ~w:00~n', [Type, Who, D6, H6])
    ;   writeln('  no clash found')
    ).
