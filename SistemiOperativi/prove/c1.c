#define MAX = 10
monitor mbb {
    obj_t q;
    condition okToRead;
    condition okToWrite;
    obj_t buffer[MAX];

    mbb () {
        // codice
    }

    procedure entry void write(obj_t* data, int ndata) {
        if (buffer.size() >= MAX || buffer.size() + ndata < MAX) {
            q.enqueue(ndata);
            okToWrite.wait();
        }
        for (int i = 0; i < ndata; i++)
            if (q.size() > 0)
                data.append(q[ndata]);
            else
                data.append(buffer[data]);
        }
        okToRead.signal();
    }

    procedure entry void read(obj_t* data, int ndata) {
        if (buffer.size == 0)
            okToRead.wait();
        buffer.append(data[ndata])
        okToWrite.signal();1
    }
}