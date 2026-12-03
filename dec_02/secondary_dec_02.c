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

#define CYCLE_LENGTH 6
const char color_cycle[CYCLE_LENGTH] = {'r', 'o', 'y', 'g', 'b', 'v'};

bool array_contains_value(const char array[], size_t length, char value) {
    for (size_t i = 0; i < length; i++) {
        if (array[i] == value) {
            return true;
        }
    }
    return false;
}

#define PROGRAM_LENGTH_LIMIT 1500

size_t read_program_from_file(char program[], const char * file) {
    FILE * file_pointer = fopen(file, "r");
    if (file_pointer == NULL) {
        crash("not able to open the input file");
    }

    char instruction;
    size_t length = 0;
    while (fscanf(file_pointer, " %c", &instruction) == 1) {
        if (!array_contains_value(color_cycle, CYCLE_LENGTH, instruction)) {
            crash("input file contains invalid program instruction");
        }
        if (length >= PROGRAM_LENGTH_LIMIT) {
            crash("input file contains program that is too long");
        }
        program[length++] = instruction;
    }

    fclose(file_pointer);
    return length;
}

uint64_t compute_travel_distance(const char program[], size_t program_length) {
    uint64_t position = 0;
    size_t wrapped_position = 0;

    for (size_t i = 0; i < program_length; i++) {
        char instruction = program[i];
        do {
            ++position;
            ++wrapped_position;
            if (wrapped_position == CYCLE_LENGTH) {
                wrapped_position = 0;
            }
        } while (color_cycle[wrapped_position] != instruction);
    }

    return position;
}

void part_1(const char * file) {
    char program[PROGRAM_LENGTH_LIMIT];
    size_t program_length = read_program_from_file(program, file);
    uint64_t distance = compute_travel_distance(program, program_length);
    printf("part 1: %llu\n", (unsigned long long) distance);
}

size_t find_array_index(const char array[], size_t length, char value) {
    for (size_t i = 0; i < length; i++) {
        if (array[i] == value) {
            return i;
        }
    }
    crash("failed to find index for value in array");
    return SIZE_MAX;
}

const char color_priority[CYCLE_LENGTH] = {'r', 'v', 'b', 'g', 'y', 'o'};

int compare_colors(const void * px, const void * py) {
    char x = *((char *) px);
    char y = *((char *) py);

    size_t x_priority = find_array_index(color_priority, CYCLE_LENGTH, x);
    size_t y_priority = find_array_index(color_priority, CYCLE_LENGTH, y);

    if (x_priority < y_priority) {
        return -1;
    }
    if (x_priority > y_priority) {
        return +1;
    }
    return 0;
}

void rearrange_program(char program[], size_t program_length) {
    qsort(&program[0], program_length, sizeof(char), compare_colors);
}

void part_2(const char * file) {
    char program[PROGRAM_LENGTH_LIMIT];
    size_t program_length = read_program_from_file(program, file);
    rearrange_program(program, program_length);
    uint64_t distance = compute_travel_distance(program, program_length);
    printf("part 2: %llu\n", (unsigned long long) distance);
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
