const mongoose = require('mongoose');
const Schema = mongoose.Schema;

const chefSchema = new Schema({
    name: { type: String, required: true}
});

const eventSchema = new Schema({
    title: { type: String, required: true },
    chef: { type: Schema.Types.ObjectId, ref: 'chef', required: true },
    date: { type: Date, required: true },
    duration: { type: Number, default: 6 },
    program: [String],
    abbinamento_vini: { type: Boolean, default: false },
    cost: { type: Number, required: function() { return this.modality.abbinamento_vini }},
    maxParticipants: { type: Number, default: 12 },
    allergie: { type: String, required: false },
    ToReceive: [String]
})