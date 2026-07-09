class Solution {
    public int countComponents(int n, int[][] edges) {
        List<Integer>[] adjacents = getAdjList(n, edges);
        boolean[] visited = new boolean[adjacents.length];
        int connectedComponents = 0;
        for (int i=0; i<adjacents.length; i++) {
            if (!visited[i]) {
                connectedComponents++;
                dfs(adjacents, i, visited);
            }
        }
        return connectedComponents;
    }

    private void dfs(List<Integer>[] adjacents, int node, boolean[] visited) {
        visited[node] = true;
        for (int adjacent : adjacents[node]) {
            if (!visited[adjacent])
                dfs(adjacents, adjacent, visited);
        }
    }

    private List<Integer>[] getAdjList(int numNodes, int[][] edges) {
        List<Integer>[] adjacents = new ArrayList[numNodes];
        for (int i=0; i<numNodes; i++) {
            adjacents[i] = new ArrayList<Integer>();
        }
        for(final int[] edge : edges) {
            adjacents[edge[0]].add(edge[1]);
            adjacents[edge[1]].add(edge[0]);
        }
        return adjacents;
    }
}
