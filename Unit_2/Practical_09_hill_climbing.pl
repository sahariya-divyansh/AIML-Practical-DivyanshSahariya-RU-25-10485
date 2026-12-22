% Name      : Divyansh Sahariya
% ERP ID    : RU-25-10485
% Unit      : 2 - Problem Solving and Searching
% Practical : 9 - Hill Climbing for numerical optimization
% Run       : swipl -g main -t halt Unit_2/Practical_09_hill_climbing.pl

% Problem: maximize f(x) = -x^2 + 6x + 5  for 0 <= x <= 10
% By calculus: f'(x) = -2x + 6 = 0, so x = 3 and f(3) = 14.

f(X, Y) :- Y is -X*X + 6*X + 5.

in_range(X) :- X >= 0, X =< 10.

neighbour(X, Step, N) :- N is X + Step, in_range(N).
neighbour(X, Step, N) :- N is X - Step, in_range(N).

% The best neighbour, kept only if it is better than the current point.
better_neighbour(X, Step, Best) :-
    f(X, Y),
    findall(V-N, ( neighbour(X, Step, N), f(N, V) ), L),
    max_member(BestV-Best, L),
    BestV > Y.

% climb(X, Step, Result): move uphill; at the top, halve the step to get closer.
climb(X, Step, Result) :-
    better_neighbour(X, Step, N), !,
    f(N, V),
    format('  step ~4f : x = ~4f  f(x) = ~4f~n', [Step, N, V]),
    climb(N, Step, Result).
climb(X, Step, Result) :-
    Step > 0.001, !,
    Half is Step / 2,
    climb(X, Half, Result).
climb(X, _, X).

run(Start) :-
    f(Start, Y),
    format('Start at x = ~4f  f(x) = ~4f~n', [Start, Y]),
    climb(Start, 1.0, X),
    f(X, Max),
    format('Maximum found at x = ~3f, f(x) = ~3f~n~n', [X, Max]).

main :-
    writeln('Maximize f(x) = -x^2 + 6x + 5 on [0, 10]'), nl,
    run(0.4), run(9.7).
