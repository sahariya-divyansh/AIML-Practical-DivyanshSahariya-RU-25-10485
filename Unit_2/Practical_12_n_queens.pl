% Name      : Divyansh Sahariya
% ERP ID    : RU-25-10485
% Unit      : 2 - Problem Solving and Searching
% Practical : 12 - N-Queens using backtracking
% Run       : swipl -g main -t halt Unit_2/Practical_12_n_queens.pl

% The solution is a list [Q1, Q2, ...] where Qi is the row of the queen in
% column i. One queen per column is therefore guaranteed, and only rows and
% diagonals need to be checked.

queens(N, Qs) :-
    numlist(1, N, Rows),
    place(Rows, [], Qs).

% place(UnusedRows, QueensPlaced, Solution)
place([], Qs, Qs).
place(Rows, Placed, Qs) :-
    select(Q, Rows, Rest),        % pick an unused row, so no row is shared
    safe(Q, 1, Placed),
    place(Rest, [Q|Placed], Qs).

% safe(Q, D, Others): Q is not on a diagonal of any queen D columns away
safe(_, _, []).
safe(Q, D, [Q1|Qs]) :-
    Q =\= Q1 + D,
    Q =\= Q1 - D,
    D1 is D + 1,
    safe(Q, D1, Qs).

print_board(N, Qs) :-
    forall(between(1, N, Row),
           ( write('  '),
             forall(member(Q, Qs), ( Q =:= Row -> write('Q ') ; write('. ') )),
             nl )).

solve(N) :-
    format('~w-Queens:~n', [N]),
    (   queens(N, Qs)
    ->  format('  First solution: ~w~n', [Qs]),
        print_board(N, Qs),
        aggregate_all(count, queens(N, _), Count),
        format('  Total solutions: ~w~n~n', [Count])
    ;   format('  No solution exists~n~n')
    ).

main :- solve(3), solve(4), solve(6), solve(8).
