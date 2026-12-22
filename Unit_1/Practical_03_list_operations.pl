% Name      : Divyansh Sahariya
% ERP ID    : RU-25-10485
% Unit      : 1 - Introduction to AI and Intelligent Agents
% Practical : 3 - List operations: append, reverse, search, length
% Run       : swipl -g main -t halt Unit_1/Practical_03_list_operations.pl

% The built-in predicates are not used, so that the recursion is visible.

% ---------- APPEND ----------
my_append([], L, L).
my_append([H|T], L, [H|R]) :-
    my_append(T, L, R).

% ---------- REVERSE (with an accumulator) ----------
my_reverse(L, R) :- rev(L, [], R).

rev([], Acc, Acc).
rev([H|T], Acc, R) :- rev(T, [H|Acc], R).

% ---------- MEMBER SEARCH ----------
my_member(X, [X|_]).
my_member(X, [_|T]) :- my_member(X, T).

% position(X, List, P): P is the first position of X, counting from 1
position(X, [X|_], 1) :- !.
position(X, [_|T], P) :-
    position(X, T, P1),
    P is P1 + 1.

% ---------- LENGTH ----------
my_length([], 0).
my_length([_|T], N) :-
    my_length(T, N1),
    N is N1 + 1.

search(X, L) :-
    (   my_member(X, L)
    ->  position(X, L, P),
        format('  ~w is found in ~w at position ~w~n', [X, L, P])
    ;   format('  ~w is not found in ~w~n', [X, L])
    ).

main :-
    A = [1, 2, 3], B = [4, 5, 6],
    writeln('Append:'),
    my_append(A, B, C),
    format('  ~w + ~w = ~w~n', [A, B, C]),
    writeln('Append run backwards (all ways to split [a,b,c]):'),
    forall(my_append(X, Y, [a, b, c]), format('  ~w and ~w~n', [X, Y])),
    writeln('Reverse:'),
    my_reverse(C, R),
    format('  reverse of ~w = ~w~n', [C, R]),
    writeln('Search:'),
    search(5, C),
    search(9, C),
    writeln('Length:'),
    my_length(C, N),
    format('  length of ~w = ~w~n', [C, N]),
    my_length([], Z),
    format('  length of [] = ~w~n', [Z]).
