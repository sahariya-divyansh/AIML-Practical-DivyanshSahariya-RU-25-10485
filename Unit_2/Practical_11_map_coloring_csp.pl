% Name      : Divyansh Sahariya
% ERP ID    : RU-25-10485
% Unit      : 2 - Problem Solving and Searching
% Practical : 11 - Map Coloring as a CSP using backtracking
% Run       : swipl -g main -t halt Unit_2/Practical_11_map_coloring_csp.pl

% The map of Australia as a Constraint Satisfaction Problem:
%   Variables   : the 7 regions
%   Domain      : the available colours
%   Constraints : neighbouring regions must have different colours

regions([wa, nt, sa, q, nsw, v, t]).

region_name(wa, 'Western Australia').   region_name(nt, 'Northern Territory').
region_name(sa, 'South Australia').     region_name(q, 'Queensland').
region_name(nsw, 'New South Wales').    region_name(v, 'Victoria').
region_name(t, 'Tasmania').

border(wa, nt).  border(wa, sa).  border(nt, sa).
border(nt, q).   border(sa, q).   border(sa, nsw).
border(sa, v).   border(q, nsw).  border(nsw, v).

adjacent(X, Y) :- border(X, Y).
adjacent(X, Y) :- border(Y, X).

% colour_map(RegionsLeft, Colours, AssignedSoFar, Solution)
% If a region has no safe colour, Prolog backtracks to the previous region.
colour_map([], _, Solution, Solution).
colour_map([R|Rest], Colours, Assigned, Solution) :-
    member(C, Colours),
    consistent(R, C, Assigned),
    colour_map(Rest, Colours, [R-C|Assigned], Solution).

consistent(R, C, Assigned) :-
    \+ ( member(Other-C, Assigned), adjacent(R, Other) ).

solve(Colours) :-
    regions(Rs),
    length(Colours, N),
    format('Using ~w colours ~w:~n', [N, Colours]),
    (   colour_map(Rs, Colours, [], Sol)
    ->  forall(( member(R, Rs), memberchk(R-C, Sol) ),
               ( region_name(R, Name), format('  ~w~t~24|~w~n', [Name, C]) )),
        aggregate_all(count, colour_map(Rs, Colours, [], _), Count),
        format('  Number of valid colourings: ~w~n~n', [Count])
    ;   format('  No solution exists~n~n')
    ).

main :-
    solve([red, green]),
    solve([red, green, blue]).
