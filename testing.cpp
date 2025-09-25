#include <bits/stdc++.h>
#include <cstdio>
#include <iostream>

#define print printf
#define LL long long
#define len(a,arr) int a = sizeof(arr) / sizeof(arr[0]);
#define printarr(v,a) for (auto x : v) {cout << x << a;};

using namespace std;

int main() {
    vector<int> v;
    v.push_back(3); // [3]
    v.push_back(2); // [3,2]
    v.push_back(5); // [3,2,5]
    printarr(v,"\n");
}
