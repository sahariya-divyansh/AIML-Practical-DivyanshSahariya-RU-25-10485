% Name      : Divyansh Sahariya
% ERP ID    : RU-25-10485
% Unit      : 1 - Introduction to AI and Intelligent Agents
% Practical : 6 - Breadth-First Search for the shortest path
% Run       : swipl -g main -t halt Unit_1/Practical_06_bfs_shortest_path.pl

% Graph (undirected):
%        a
%       / \
%      b   c
%     / \   \
%    d   e - f
%     \     /
%      g - h          i  (not connected to anything)

edge(a, b).  edge(a, c).
edge(b, d).  edge(b, e).
edge(c, f).  edge(e, f).
edge(d, g).  edge(g, h).
edge(f, h).

node(i).
node(N) :- edge(N, _) ; edge(_, N).

connected(X, Y) :- edge(X, Y).
connected(X, Y) :- edge(Y, X).

% bfs(Queue, Goal, Visited, Path, Order)
% The queue holds whole paths, each stored in reverse (newest node first).
% BFS takes the oldest path first, so the first path that reaches the goal
% has the fewest edges.
bfs([[Goal|Rest]|_], Goal, _, Path, [Goal]) :- !,
    reverse([Goal|Rest], Path).
bfs([[Node|Rest]|Queue], Goal, Visited, Path, [Node|Order]) :-
    findall([Next, Node|Rest],
            ( connected(Node, Next), \+ memberchk(Next, Visited) ),
            NewPaths),
    findall(N, member([N|_], NewPaths), NewNodes),
    append(Visited, NewNodes, Visited1),
    append(Queue, NewPaths, Queue1),
    bfs(Queue1, Goal, Visited1, Path, Order).

shortest_path(Start, Goal, Path, Order) :-
    once(node(Start)), once(node(Goal)),
    bfs([[Start]], Goal, [Start], Path, Order).

show(S, G) :-
    format('From ~w to ~w:~n', [S, G]),
    (   shortest_path(S, G, Path, Order)
    ->  length(Path, N), Edges is N - 1,
        atomic_list_concat(Path, ' -> ', Text),
        format('  Order of visiting : ~w~n', [Order]),
        format('  Shortest path     : ~w  (~w edges)~n', [Text, Edges])
    ;   writeln('  No path exists')
    ).

main :- show(a, h), show(d, f), show(a, a), show(a, i).
