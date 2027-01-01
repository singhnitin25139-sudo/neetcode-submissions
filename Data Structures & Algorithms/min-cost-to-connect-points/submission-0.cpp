
class Solution {
public:
    int minCostConnectPoints(vector<vector<int>>& points) {

        int n = points.size();

        vector<int> dist(n, INT_MAX);
        vector<bool> visited(n, false);

        dist[0] = 0;

        int ans = 0;

        for (int i = 0; i < n; i++) {

            int minDist = INT_MAX;
            int u = -1;

            // Find the unvisited point with minimum distance
            for (int j = 0; j < n; j++) {

                if (!visited[j] && dist[j] < minDist) {
                    minDist = dist[j];
                    u = j;
                }
            }

            // Include this point in MST
            visited[u] = true;
            ans += minDist;

            // Update distances of remaining points
            for (int v = 0; v < n; v++) {

                if (!visited[v]) {

                    int cost = abs(points[u][0] - points[v][0])
                             + abs(points[u][1] - points[v][1]);

                    dist[v] = min(dist[v], cost);
                }
            }
        }

        return ans;
    }
};
