
class Solution {
public:
    int networkDelayTime(vector<vector<int>>& times, int n, int k) {

        // Create adjacency list
        vector<vector<pair<int, int>>> adj(n + 1);

        for (auto& t : times) {
            int u = t[0];
            int v = t[1];
            int w = t[2];

            adj[u].push_back({v, w});
        }

        // Initialize distances
        vector<int> dist(n + 1, INT_MAX);

        dist[k] = 0;

        // Min heap: {distance, node}
        priority_queue<
            pair<int, int>,
            vector<pair<int, int>>,
            greater<pair<int, int>>
        > pq;

        pq.push({0, k});

        // Dijkstra's Algorithm
        while (!pq.empty()) {

            auto [d, node] = pq.top();
            pq.pop();

            // Skip outdated entries
            if (d > dist[node]) {
                continue;
            }

            for (auto& edge : adj[node]) {

                int nextNode = edge.first;
                int weight = edge.second;

                if (d + weight < dist[nextNode]) {

                    dist[nextNode] = d + weight;

                    pq.push({dist[nextNode], nextNode});
                }
            }
        }

        // Find maximum shortest distance
        int ans = 0;

        for (int i = 1; i <= n; i++) {

            if (dist[i] == INT_MAX) {
                return -1;
            }

            ans = max(ans, dist[i]);
        }

        return ans;
    }
};
