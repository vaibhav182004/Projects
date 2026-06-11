#include <stdio.h>
#include <stdlib.h>

static int zones[100];
static int timers[100];
static int total_zones = 10;

static int total_requests = 0;
static int successful_rides = 0;
static int missed_rides = 0;

void init_zones(int n) {
    total_zones = n;
    for (int i = 0; i < n; i++) {
        zones[i] = 0;
        timers[i] = 0;
    }
}

void add_driver(int zone) {
    if (zone >= 0 && zone < total_zones) {
        zones[zone]++;
        timers[zone] = (rand() % 5) + 3;
    }
}

void remove_driver(int zone) {
    if (zone >= 0 && zone < total_zones && zones[zone] > 0)
        zones[zone]--;
}

void advance_time() {
    for (int i = 0; i < total_zones; i++) {
        if (timers[i] > 0) {
            timers[i]--;
            if (timers[i] == 0 && zones[i] > 0) {
                zones[i]--;
            }
        }
    }
}

int get_driver_count(int zone) {
    if (zone >= 0 && zone < total_zones)
        return zones[zone];
    return -1;
}

int get_total_zones() {
    return total_zones;
}

int find_nearest_driver(int zone) {
    int left = zone - 1, right = zone + 1;
    while (left >= 0 || right < total_zones) {
        if (left >= 0 && zones[left] > 0) return left;
        if (right < total_zones && zones[right] > 0) return right;
        left--;
        right++;
    }
    return -1;
}

int simulate_rider(int zone) {
    total_requests++;
    if (zones[zone] > 0) {
        remove_driver(zone);
        successful_rides++;
        return zone;
    }
    int nearest = find_nearest_driver(zone);
    if (nearest != -1) {
        remove_driver(nearest);
        successful_rides++;
    } else {
        missed_rides++;
    }
    return nearest;
}

int get_total_requests() { return total_requests; }
int get_successful_rides() { return successful_rides; }
int get_missed_rides() { return missed_rides; }

void save_to_file(const char* filename) {
    FILE *fp = fopen(filename, "w");
    for (int i = 0; i < total_zones; i++) {
        fprintf(fp, "%d ", zones[i]);
    }
    fclose(fp);
}

void load_from_file(const char* filename) {
    FILE *fp = fopen(filename, "r");
    for (int i = 0; i < total_zones && !feof(fp); i++) {
        fscanf(fp, "%d", &zones[i]);
    }
    fclose(fp);
}
