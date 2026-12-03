#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>
#include <stdint.h>

void crash(const char * error_message) {
    fputs("CRASH ERROR: ", stderr);
    fputs(error_message, stderr);
    fputs("\n", stderr);
    exit(EXIT_FAILURE);
}

#define LARGEST_CONTAINER_ID 999
#define CONTAINER_IDS_ARRAY_SIZE 2500

size_t read_container_ids(uint32_t container_ids[], const char * file) {
    size_t count = 0;
    FILE * file_pointer = fopen(file, "r");
    if (file_pointer == NULL) {
        crash("unable to open the input file");
    }

    unsigned long long container_id = 0;
    while (fscanf(file_pointer, "%llu", &container_id) == 1) {
        if (container_id > LARGEST_CONTAINER_ID) {
            crash("input file has a container ID that is too large");
        }
        if (count >= CONTAINER_IDS_ARRAY_SIZE) {
            crash("input file has too many container IDs");
        }
        container_ids[count++] = (uint32_t) container_id;
    }

    fclose(file_pointer);
    return count;
}

size_t get_index_of_maximum(const uint32_t array[], size_t count) {
    if (count == 0) {
        crash("cannot get index of maximum in empty array");
    }
    size_t best_index_so_far = 0;
    for (size_t i = 1; i < count; i++) {
        if (array[i] > array[best_index_so_far]) {
            best_index_so_far = i;
        }
    }
    return best_index_so_far;
}

#define HOW_MANY_MOST_COMMON 3

void find_most_common_ids(
    uint32_t most_common_ids[],
    const uint32_t container_ids[],
    size_t ids_count
) {
    uint32_t ids_histogram[LARGEST_CONTAINER_ID + 1];
    for (size_t i = 0; i <= LARGEST_CONTAINER_ID; i++) {
        ids_histogram[i] = 0;
    }

    for (size_t j = 0; j < ids_count; j++) {
        uint32_t container_id = container_ids[j];
        if (container_id > LARGEST_CONTAINER_ID) {
            crash("container ID is too large for IDs histogram");
        }
        ids_histogram[(size_t) container_id] += 1;
    }

    for (size_t k = 0; k < HOW_MANY_MOST_COMMON; k++) {
        uint32_t container_id = (uint32_t) get_index_of_maximum(
            ids_histogram, LARGEST_CONTAINER_ID + 1
        );
        most_common_ids[k] = container_id;
        ids_histogram[(size_t) container_id] = 0;
    }
}

uint32_t get_product(const uint32_t array[], size_t count) {
    uint32_t result = 1;
    for (size_t i = 0; i < count; i++) {
        result *= array[i];
    }
    return result;
}

void part_1(const char * file) {
    uint32_t container_ids[CONTAINER_IDS_ARRAY_SIZE];
    size_t ids_count = read_container_ids(container_ids, file);

    uint32_t most_common_ids[HOW_MANY_MOST_COMMON];
    find_most_common_ids(most_common_ids, container_ids, ids_count);

    uint32_t product = get_product(most_common_ids, HOW_MANY_MOST_COMMON);
    printf("part 1: %llu\n", (unsigned long long) product);
}

size_t get_index_of_nonzero_minimum(const uint32_t array[], size_t count) {
    if (count == 0) {
        crash("cannot get index of nonzero minimum in empty array");
    }

    bool array_is_all_zeros = true;
    size_t best_index_so_far = 0;
    for (size_t i = 0; i < count; i++) {
        if (array[i] > 0) {
            array_is_all_zeros = false;
            best_index_so_far = i;
            break;
        }
    }
    if (array_is_all_zeros) {
        crash("cannot get index of nonzero minimum from an array of zeros");
    }

    for (size_t i = best_index_so_far + 1; i < count; i++) {
        if (array[i] > 0 && array[i] < array[best_index_so_far]) {
            best_index_so_far = i;
        }
    }

    return best_index_so_far;
}

#define HOW_MANY_LEAST_COMMON HOW_MANY_MOST_COMMON

void find_least_common_ids(
    uint32_t least_common_ids[],
    const uint32_t container_ids[],
    size_t ids_count
) {
    uint32_t ids_histogram[LARGEST_CONTAINER_ID + 1];
    for (size_t i = 0; i <= LARGEST_CONTAINER_ID; i++) {
        ids_histogram[i] = 0;
    }

    for (size_t j = 0; j < ids_count; j++) {
        uint32_t container_id = container_ids[j];
        if (container_id > LARGEST_CONTAINER_ID) {
            crash("container ID is too large for IDs histogram");
        }
        ids_histogram[(size_t) container_id] += 1;
    }

    for (size_t k = 0; k < HOW_MANY_LEAST_COMMON; k++) {
        uint32_t container_id = (uint32_t) get_index_of_nonzero_minimum(
            ids_histogram, LARGEST_CONTAINER_ID + 1
        );
        least_common_ids[k] = container_id;
        ids_histogram[(size_t) container_id] = 0;
    }
}

void part_2(const char * file) {
    uint32_t container_ids[CONTAINER_IDS_ARRAY_SIZE];
    size_t ids_count = read_container_ids(container_ids, file);

    uint32_t least_common_ids[HOW_MANY_LEAST_COMMON];
    find_least_common_ids(least_common_ids, container_ids, ids_count);

    uint32_t product = get_product(least_common_ids, HOW_MANY_LEAST_COMMON);
    printf("part 2: %llu\n", (unsigned long long) product);
}

int main(int argc, char ** argv) {
    if (argc != 2) {
        fprintf(stderr, "one argument is required: input file path\n");
        return EXIT_FAILURE;
    }

    part_1(argv[1]);
    part_2(argv[1]);

    return EXIT_SUCCESS;
}
