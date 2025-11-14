#include<stdio.h>
#include<unistd.h>
#include<errno.h>
#include<stdlib.h>
#include<sys/stat.h>

int main (int argc, char* argv[]) {
  struct stat buf;
  int err = stat(argv[1], &buf);
  if (err == -1) {
    perror("stat");
    exit(255);
  }
  printf("nlink %d\n", buf.st_nlink);
  printf("uid %d\n", buf.st_uid);
  printf("gid %d\n", buf.st_gid);
  printf("perm %o\n", buf.st_mode & 07777); // 0xfff
}
