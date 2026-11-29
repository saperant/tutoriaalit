// Tuottanut minihls: mac
module mac (
    input  wire               clk,
    input  wire               rst,
    input  wire               ap_start,
    output wire               ap_done,
    output wire               ap_idle,
    output wire               ap_ready,
    output wire         [2:0] x_address0,
    output wire               x_ce0,
    input  wire signed [11:0] x_q0,
    output wire         [2:0] c_address0,
    output wire               c_ce0,
    input  wire  signed [9:0] c_q0,
    output reg  signed [21:0] ap_return
);
    // Tilakone
    localparam S_IDLE = 3'd0;
    localparam S_LOHKO1 = 3'd1;
    localparam S_SUMMA = 3'd2;
    localparam S_LOHKO3 = 3'd3;
    localparam S_DONE = 3'd4;
    reg [2:0] tila;
    reg [2:0] l2_n;
    reg [0:0] l2_ks;
    wire l1_j0 = tila == S_LOHKO1;
    wire l2_j0 = tila == S_SUMMA && l2_ks == 1'd0;
    wire l2_j1 = tila == S_SUMMA && l2_ks == 1'd1;
    wire l3_j0 = tila == S_LOHKO3;
    assign ap_done = tila == S_DONE;
    assign ap_idle = tila == S_IDLE;
    assign ap_ready = tila == S_DONE;
// @alku datapolku
    // Muuttujat ja vaiherekisterit
    reg signed [21:0] m_s;
    // Datapolku
    // lohko1: II 1, vaiheita 1
    // summa: II 2, vaiheita 1
    wire signed [21:0] t1 = m_s;
    wire signed [31:0] t2 = {29'd0, l2_n};
    wire signed [11:0] t3 = x_q0;
    wire signed [9:0] t4 = c_q0;
    wire signed [21:0] t5 = $signed({{10{t3[11]}}, t3})
                            * $signed({{12{t4[9]}}, t4});
    wire signed [22:0] t6 = {t1[21], t1} + {t5[21], t5};
    wire signed [21:0] t7 = t6[21:0];
    // lohko3: II 1, vaiheita 1
    wire signed [21:0] t9 = m_s;
// @loppu datapolku
    // Portit
    assign x_address0 = t2[2:0];
    assign x_ce0 = l2_j0;
    assign c_address0 = t2[2:0];
    assign c_ce0 = l2_j0;
    always @(posedge clk) begin
        if (rst) begin
            tila <= S_IDLE;
        end else begin
            case (tila)
            S_IDLE: if (ap_start) begin
                tila <= S_LOHKO1;
            end
            S_LOHKO1: begin
                tila <= S_SUMMA;
                l2_n <= 0;
                l2_ks <= 0;
            end
            S_SUMMA: begin
                l2_ks <= l2_ks == 1'd1 ? 1'd0 : l2_ks + 1'b1;
                if (l2_ks == 1'd1) begin
                    if (l2_n != 3'd7) l2_n <= l2_n + 1'b1;
                    else begin
                        tila <= S_LOHKO3;
                    end
                end
            end
            S_LOHKO3: begin
                tila <= S_DONE;
            end
            S_DONE: tila <= S_IDLE;
            default: tila <= S_IDLE;
            endcase
        end
    end
    always @(posedge clk) begin
        if (l1_j0) m_s <= 22'sd0;
        if (l2_j1) m_s <= t7;
        if (l3_j0) ap_return <= t9;
    end
endmodule
